"""Check normalized Schubert mixed signs at positive Jacobi nodes 13–18."""

from argparse import ArgumentParser
from fractions import Fraction
from math import factorial

from check_higher_nodes import refined, require_worker
from flint import arb_poly


def affine(poly, constant, slope=1):
    return poly(arb_poly([constant, slope]))


def main():
    require_worker()
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("node", type=int, choices=range(13, 19))
    parser.add_argument("mask", type=int, choices=range(4))
    arguments = parser.parse_args()

    refined.previous.MAX_ROOT = 60
    refined.CAPS = tuple(Fraction(k, 200) for k in range(20, 4, -1))
    refined.ctx.prec = 640
    root = refined.enclose_root(arguments.node)
    argument_bound = int(root.upper().ceil().unique_fmpz())+2
    for degree in range(208, 321, 16):
        remainder_order = degree-13
        if argument_bound**remainder_order*10**52 < factorial(remainder_order):
            break
    else:
        raise ArithmeticError("Bessel polynomial remainder exceeds the debit")
    refined.previous.fourier.ORDER = degree
    original_affine = refined.previous.fourier.affine
    exact_sample = arb_poly([3, -2, 4, -7])
    assert affine(exact_sample, 2, -1).coeffs() == original_affine(exact_sample, 2, -1).coeffs()
    refined.previous.fourier.affine = affine
    print(f"Bessel degree {degree}, real argument bound {argument_bound}", flush=True)
    refined.certify(arguments.node, arguments.mask)


if __name__ == "__main__":
    main()
