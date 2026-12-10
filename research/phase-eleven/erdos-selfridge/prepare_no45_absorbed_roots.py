"""Rational envelopes for shallow prime labels absorbed at their own stage."""

from fractions import Fraction as F
from sys import argv, stderr

from verify_folded_by_depth import cofactor_weights
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import caps, odd_primes_through


SCALE = 10**6
RESERVE = F(261175342, 10**9)
HEAD = F(738582927, 10**9)
LOW = F(1, 3)
HIGH = F(10, 27)
COUNTS = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def ceilings(x):
    return -(-x.numerator*SCALE // x.denominator)


def discounts():
    result = {}
    before_full = before_uniform = F(1)
    ranks = caps(list(odd_primes_through(997)))
    for prime, cap in ranks.items():
        before_uniform *= 1-F(1, prime)
        nonzero = 1-before_uniform
        tail_four = F(2, 27)+F(16, 27)*nonzero
        future = HEAD*max(F(1, prime)/tail_four, F(3, prime)**2/(2*nonzero))
        future = min(future, 1/cap)
        delta, a = 1-1/cap, F(2, prime-1)
        smaller_cap = lambda z: cap if z >= delta else 1/(1-z)
        loss = lambda z: cap*max(F(0), z-delta)
        saving = [F(0)]
        for multiplicity in (1, 2):
            b = a+F(multiplicity, prime)
            discount = cap*F(multiplicity, prime) - (loss(b)-loss(a))
            discount -= (smaller_cap(b)-smaller_cap(a))*future
            assert 0 <= discount <= cap*F(multiplicity, prime)
            saving.append(before_full*discount)
        weight = cap/prime
        result[prime] = weight, saving
        before_full *= 1-weight
    return sorted(result.values(), reverse=True)


def cost(weight, saving, short_count, long_count, short):
    long = 1-short
    if not short_count:
        return long*long_count*weight - (long-F(2, 9))*saving[long_count]
    if not long_count:
        return short*short_count*weight - (short-F(2, 9))*saving[short_count]
    assert short_count == long_count == 1
    return weight-(short-F(2, 9))*saving[2]-(long-short)*saving[1]


def envelope(ranks, short):
    # All unlisted primes have weight at most 2/998 and may take zero discount.
    tail = [cost(F(2, 998), [F(0)]*3, s, l, short) for s, l in COUNTS]
    table = [None] * 6
    for i in reversed(range(len(ranks))):
        weight, saving = ranks[i]
        tail = [max(t, cost(weight, saving, s, l, short))
                for t, (s, l) in zip(tail, COUNTS)]
        if i < len(table):
            table[i] = tail
    return table


def matches(compatibility, extra_probability):
    standard = [(s, l, (1-extra_probability)/6) for s in range(3)
                for l in range(3) if s != l]
    extra = [(3, i, extra_probability/3) if compatibility == "short"
             else (i, 3, extra_probability/3) for i in range(3)]
    return standard+extra


def average_bounds(compatibility, p, extra_probability, table):
    matchings = matches(compatibility, extra_probability)
    ordinary = [sum(t*(p*(s == i)+(1-p)*(l == i)) for s, l, t in matchings)
                for i in range(4)]
    marked = [sum(t*(p*(s == i)+(1-p)*(l+4 == i)) for s, l, t in matchings)
              for i in range(8)]
    standard_pair = max(ordinary)+max(marked)
    joint_deep = max(max(ordinary), 2*max(marked))
    types = [tuple(COUNTS.index((int(b == s)+int(c == s), int(b == l)+int(c == l+4)))
                   for s, l, _ in matchings) for b in range(4) for c in range(8)]
    fractions = [t for _, _, t in matchings]
    best_primes = [max(sum(t*values[i] for t, i in zip(fractions, vector)) for vector in types)
                   for values in table]
    return best_primes, standard_pair, joint_deep


def shapes(compatibility, tables, prime, composite, deep):
    alive = set()
    maximum = F(0)
    nodes = sorted(tables)
    for low, high in zip(nodes, nodes[1:]):
        centre = (low+high)/2
        extra = (1-centre)/(3*centre) if compatibility == "short" else F(1, 4)
        for p in (low, high):
            payments, usual, exceptional = average_bounds(compatibility, p, extra, tables[p])
            for n_prime in range(7):
                for n_comp in range(7-n_prime):
                    n_deep = 6-n_prime-n_comp
                    bound = sum(payments[:n_prime]) + usual*sum(composite[:n_comp]+deep[1:n_deep])
                    if n_deep:
                        bound += exceptional*deep[0]
                    assert sum(prime[:n_prime] + composite[:n_comp] + deep[:n_deep]) >= bound
                    maximum = max(maximum, bound)
                    if bound >= RESERVE:
                        alive.add((n_prime, n_comp, n_deep))
    return sorted(alive), maximum


def main():
    prime, composite = cofactor_types(8)
    weights = cofactor_weights(25)
    deep = sorted((w/3**j for w in weights for j in range(1, 7)), reverse=True)
    assert deep[5] > max(weights[-1]/3, weights[0]/3**7)
    ranking = discounts()
    assert prime[:6] == [w for w, _ in ranking[:6]]
    nodes = [LOW+(HIGH-LOW)*i/4 for i in range(5)]
    tables = {p: envelope(ranking, p) for p in nodes}
    long, long_bound = shapes("long", tables, prime, composite, deep)
    print("long extra:", ceilings(long_bound), "at scale", SCALE, "shapes", long, file=stderr)
    assert not long
    if len(argv) == 1:
        return
    if argv[1:] != ["short"]:
        raise SystemExit("use no argument for the long-branch bound, or short for the root table")
    short, short_bound = shapes("short", tables, prime, composite, deep)
    print("short extra average:", ceilings(short_bound), "at scale", SCALE,
          "shapes", short, file=stderr)
    print(len(short))
    for p, c, d in short:
        print(p, c, d)
        print(*(ceilings(w) for w in prime[:p] + composite[:c] + deep[:d]))
        for bound in (LOW, HIGH):
            for cells in tables[bound][:p]:
                print(*(ceilings(x) for x in cells))


if __name__ == "__main__":
    main()
