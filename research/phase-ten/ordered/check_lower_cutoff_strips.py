"""Exact small-cutoff beta-slice polynomials and real-mean comparisons."""

from fractions import Fraction as Q

from check_cutoff_six_strip import certify, initial_bernstein, lower_polynomial


def mean_lower(j, x):
    if x == 0:
        return Q(1, j + 1)
    term = Q(1)
    total = Q(1)
    for l in range(1, 13):
        term *= x / (j + l)
        total += term
    first_tail = term * x / (j + 13)
    upper = total + first_tail / (1 - x / (j + 14))
    return 1 - j / x + j / (x * upper)


def check_middle(j, width, radius, log_loss):
    # On each exact cell X in [lo,hi], d*alpha>q is equivalent to
    # (width^2-10)*alpha^2 - 2*X*q*alpha - q^2 > 0.
    limit_squared = radius**2 - width**2
    step = Q(1, 40)
    lo = Q(0)
    gaps = []
    while lo**2 <= limit_squared:
        hi = lo + step
        alpha = mean_lower(j, lo)
        if alpha <= 0:
            raise ArithmeticError(("mean", j, lo, alpha))
        gap = width**2 - 10 - 2 * hi * log_loss / alpha - (log_loss / alpha)**2
        if gap <= 0:
            raise ArithmeticError(("middle radius", j, lo, hi, gap))
        gaps.append(gap)
        lo = hi
    return len(gaps), min(gaps)


if __name__ == "__main__":
    for j, width, radius, log_loss in [
        (3, Q(19, 4), Q(29, 4), Q(8, 15)),
        (4, Q(21, 4), Q(33, 4), Q(9, 20)),
        (5, Q(11, 2), Q(33, 4), Q(9, 20)),
    ]:
        polynomial = lower_polynomial(j - 1, width)
        n, depth, lower = certify(initial_bernstein(polynomial))
        cells, gap = check_middle(j, width, radius, log_loss)
        print(f"cutoff={j}, width={width}, Bernstein leaves={n}, depth={depth}, "
              f"lower={lower}, mean cells={cells}, squared gap={gap}")
