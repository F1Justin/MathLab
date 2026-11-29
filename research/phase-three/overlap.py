"""Calculate the step-function overlap at every lag by exact integer multiplication."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import gzip
from hashlib import sha256
import json
from pathlib import Path


def correlations(heights, denominator):
    n = len(heights)
    # Each coefficient is at most n*D^2, so the product has no carries between blocks.
    width = ((n*denominator**2).bit_length()+7)//8

    def packed(entries):
        return int.from_bytes(b"".join(x.to_bytes(width, "little") for x in entries), "little")

    whole = packed(heights) * packed(denominator-h for h in reversed(heights))
    raw = whole.to_bytes(width*(2*n-1), "little")
    return [int.from_bytes(raw[i:i+width], "little") for i in range(0,len(raw),width)]


def run(path, flint=False):
    with gzip.open(path, "rt") as handle:
        body = json.load(handle)
    heights, denominator = body["heights"], body["denominator"]
    n = len(heights)
    assert all(isinstance(h,int) and 0 <= h <= denominator for h in heights)
    assert 2*sum(heights) == n*denominator
    scores = correlations(heights,denominator)
    if flint:
        from flint import fmpz_poly
        product = fmpz_poly(heights)*fmpz_poly([denominator-h for h in reversed(heights)])
        assert all(int(product[i]) == score for i,score in enumerate(scores))
    maximum = max(scores)
    lags = [i-n+1 for i,v in enumerate(scores) if v==maximum]
    bound = Fraction(2*maximum, n*denominator**2)
    assert bound < Fraction("0.380856012588")
    with localcontext() as ctx:
        ctx.prec = 45
        print("grid cells",n,"maximizing lags",lags)
        print("upper bound",bound,Decimal(bound.numerator)/Decimal(bound.denominator))
    print("certificate sha256",sha256(path.read_bytes()).hexdigest())
    return bound


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--flint",action="store_true",help="also compare every coefficient with FLINT")
    args = parser.parse_args()
    run(Path(__file__).with_name("overlap.json.gz"),args.flint)
