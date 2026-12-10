"""Reconstruct every K-valued exterior circle intersection surviving the finite sieve."""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import gzip
from itertools import product
import json
from math import gcd, isqrt
from pathlib import Path
from runpy import run_path
import sys


HERE = Path(__file__).resolve().parent
circle = run_path(str(HERE / "finish-unit-circle-cover.py"))
trig = run_path(str(HERE / "export-unit-circles.py"))
SCALE = 343
EMBEDDINGS = tuple(j for j in range(1,21) if gcd(j,42)==1)


def scale(factor,row):
    return tuple(factor*x for x in row)


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def integer_ceil(a,b):
    return -(-a//b)


def invert_matrix(matrix):
    n = len(matrix)
    rows = [list(map(Fraction,row))+[Fraction(i==j) for j in range(n)]
            for i,row in enumerate(matrix)]
    for i in range(n):
        k = next(k for k in range(i,n) if rows[k][i])
        rows[i],rows[k] = rows[k],rows[i]
        rows[i] = [v/rows[i][i] for v in rows[i]]
        for k in range(n):
            if k!=i and rows[k][i]:
                a = rows[k][i]
                rows[k] = [u-a*v for u,v in zip(rows[k],rows[i])]
    assert [row[:n] for row in rows] == [[i==j for j in range(n)] for i in range(n)]
    return [row[n:] for row in rows]


class TraceSquares:
    def __init__(self,seed):
        self.seed = seed
        self.factor = trig["TRIG_SCALE"]
        self.base_cos = [row[0] for row in trig["trig_intervals"]()]
        # The cosines in all real embeddings, from exact symmetry.
        self.cosines = [self.cosine(k) for k in range(42)]
        traces = []
        for j in range(23):
            row = tuple(sum(seed.power(j*k)[i] for k in (*EMBEDDINGS,*(-e for e in EMBEDDINGS)))
                        for i in range(12))
            assert row[1:]==seed.ZERO[1:]
            traces.append(row[0])
        assert traces[0]==12
        self.back = invert_matrix([[traces[i+j] for j in range(12)] for i in range(12)])

    def cosine(self,k):
        k %= 42
        if k>21:
            k = 42-k
        if k<=10:
            return self.base_cos[k]
        lo,hi = self.base_cos[21-k]
        return -hi,-lo

    def embedding(self,row,k):
        lo=hi=0
        for j,a in enumerate(row):
            x,y = self.cosines[k*j%42]
            if a<0:
                x,y = y,x
            lo += a*x
            hi += a*y
        return lo,hi

    def square_root(self,row):
        seed = self.seed
        if row==seed.ZERO:
            return seed.ZERO
        magnitudes = []
        for k in EMBEDDINGS:
            lo,hi = self.embedding(row,k)
            if hi<=0:
                return None
            magnitudes.append((isqrt(max(lo,0)*self.factor),isqrt(hi*self.factor)+1))
        products = []
        for j in range(12):
            entries = []
            for k,(a,b) in zip(EMBEDDINGS,magnitudes):
                c,d = self.cosines[k*j%42]
                options = (a*c,a*d,b*c,b*d)
                entries.append((2*min(options),2*max(options)))
            products.append(entries)
        denominator = self.factor**2
        for tail in product((1,-1),repeat=5):
            signs = (1,*tail)
            traces = []
            for entries in products:
                lo=hi=0
                for sign,(a,b) in zip(signs,entries):
                    if sign>0:
                        lo+=a
                        hi+=b
                    else:
                        lo-=b
                        hi-=a
                low,high = integer_ceil(lo,denominator),hi//denominator
                if low>high:
                    break
                assert low==high, "increase the precision of the trace enclosure"
                traces.append(low)
            if len(traces)!=12:
                continue
            coefficients = tuple(sum(x*t for x,t in zip(row,traces)) for row in self.back)
            if any(v.denominator!=1 for v in coefficients):
                continue
            root = tuple(map(int,coefficients))
            if seed.multiply(root,root)==row:
                return root
        return None


def recover(old, rows, seed, squares):
    target = (SCALE**2,)+seed.ZERO[1:]
    opposite = scale(4,target)
    pi3 = seed.power_of_pi(3)
    perpendicular = seed.difference(seed.power(14),seed.power(28))
    exterior = defaultdict(set)
    stats = Counter()
    for i,j in rows:
        p,q = old[i],old[j]
        d = seed.difference(q,p)
        D = seed.squared_modulus(d)
        slack = seed.difference(opposite,D)
        center = scale(Fraction(1,2),add(p,q))
        if slack==seed.ZERO:
            found = (center,)
            stats["tangent_pairs"] += 1
        else:
            lo,hi = squares.embedding(slack,1)
            if hi<=0:
                stats["far_pairs"] += 1
                continue
            assert lo>0, "increase the precision of the chord comparison"
            gamma = scale(3,seed.multiply(D,slack))
            root = squares.square_root(gamma)
            if root is None:
                stats["not_in_K"] += 1
                continue
            parts = circle["inverse"](D)
            inverse = tuple(parts+[0]*(12-len(parts)))
            assert seed.multiply(D,inverse)==seed.power(0)
            direction = seed.multiply(seed.multiply(perpendicular,d),seed.multiply(root,inverse))
            offset = scale(Fraction(1,6),direction)
            found = add(center,offset),seed.difference(center,offset)
            stats["secant_pairs_in_K"] += 1
        for x in found:
            assert all(seed.squared_modulus(seed.difference(x,y))==target for y in (p,q))
            assert any(Fraction(a,SCALE).denominator!=1 for a in seed.multiply(x,pi3))
            exterior[x].add((i,j))
    return exterior,stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs",type=Path)
    parser.add_argument("pairs",type=Path)
    parser.add_argument("--source",type=Path,required=True)
    parser.add_argument("--output",type=Path,required=True)
    parser.add_argument("--cross-check",type=Path)
    args = parser.parse_args()
    sys.path.insert(0,str(args.source.resolve()))
    helper = run_path(str(args.source/"verify-reduced-terminal-distances.py"))
    seed = helper["seed"]
    with gzip.open(args.source/"seed-amalgam-colourings.json.gz","rt") as file:
        placed = next(r["placements"] for r in json.load(file)["amalgams"] if r["points"]==1693)
    old = seed.point_set(seed.read_seeds(args.inputs),3,placed)
    assert len(old)==1693
    rows = [tuple(map(int,s.split())) for s in args.pairs.read_text().splitlines()]
    assert rows==sorted(set(rows)) and all(0<=a<b<len(old) for a,b in rows)
    exterior,stats = recover(old,rows,seed,TraceSquares(seed))
    result = []
    counts = Counter()
    for x, listed_pairs in sorted(exterior.items()):
        neighbors = sorted({a for pair in listed_pairs for a in pair})
        assert len(listed_pairs)==len(neighbors)*(len(neighbors)-1)//2
        counts[len(neighbors)] += 1
        result.append({"scaled_cyclotomic_coordinates":circle["q_out"](x),"scale":SCALE,
                       "old_unit_neighbours":neighbors})
    if args.cross_check:
        wanted = json.loads(args.cross_check.read_text())["outside_M3"]
        sort = lambda row: row["scaled_cyclotomic_coordinates"]
        assert sorted(wanted,key=sort)==sorted((r for r in result if len(r["old_unit_neighbours"])>=3),key=sort)
    summary = {"reviewed_pairs":len(rows),"counts":dict(stats),"degree_distribution":dict(counts)}
    args.output.write_text(json.dumps({**summary,"outside_M3_in_K":result},sort_keys=True)+"\n")
    print(json.dumps(summary,sort_keys=True))


if __name__ == "__main__":
    main()
