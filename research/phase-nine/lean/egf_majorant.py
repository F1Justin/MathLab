"""Finite rational comparison for the scalar coefficient residual."""
from fractions import Fraction as Q
from math import ceil


def modulus_sum(ratio):
    # Bound sum s |w_s| (9/ratio)^s / s!, including the infinite extension.
    x = 9/ratio
    term = Q(1)
    value = Q(0)
    for s in range(1, 65):
        term *= x/s
        value += s*term*(1 if s < 9 else Q(60293,125000))
    # Beyond s=65 consecutive s*x^s/s! have ratio x/s <= 9/65.
    next_term = x*term
    return value + 2*next_term


def majorant(n):
    ratios = [Q(a, 32) for a in range(32, 97)]
    ratios += [Q(a, 4) for a in range(13, 41)] + [Q(a) for a in (12,16,24,32,64)]
    ratios = sorted(set(ratios))
    starts = [ceil(modulus_sum(v)+Q(1,2)) for v in ratios]
    counts = {}
    for i in range(1,n+1):
        # The last, largest ratio is admissible already at i=1.
        pick = next(v for v,k in zip(ratios,starts) if k<=i)
        counts[pick] = counts.get(pick,0)+1
    product=Q(2)
    for ratio, length in counts.items():
        product*=ratio**length
    exponent=product.numerator.bit_length()-product.denominator.bit_length()+1
    if exponent < 0 or product >= 1<<exponent:
        raise ArithmeticError('Dyadic bound on the rational product')
    return exponent, counts


if __name__=='__main__':
    exp, groups=majorant(18420)
    print('finite amplification exponent:',exp,'occupied slope blocks:',len(groups))
