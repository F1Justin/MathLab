"""Rational inequalities for gamma-fold.md, including all j >= 21."""
from fractions import Fraction as F
from math import factorial


def check_bounds():
    log_lower = F(".693")
    log_upper = F(".694")
    log_sum = sum(F(2, (2*k + 1) * 3**(2*k + 1)) for k in range(4))
    log_remainder = F(2, 9 * 3**9) * F(9, 8)
    assert log_lower < log_sum < log_sum + log_remainder < log_upper
    short = F("1.39")
    assert 2 * log_upper < short
    assert 1 - F(1, factorial(3)) > 1 / short
    assert F(3, 2) * log_lower > 1    # x < 1 implies j >= 4
    delta = 1 - log_lower
    assert 2 * delta < 1               # n [z^n]K decreases beyond m+1
    assert 1 - delta > 2 * F(1, 4) / (1 - F(1, 4))

    ranges = [
        (4, 4, 2, ".924", "1", ".54"),
        (5, 5, 2, ".866", ".92", ".50"),
        (6, 6, 2, ".8316", ".87", ".525"),
        (7, 10, 3, ".770", ".83", ".16"),
        (11, 15, 3, ".7425", ".78", ".20"),
        (16, 20, 3, ".729", ".75", ".24"),
        (21, None, 4, ".693", ".75", ".05"),
    ]
    expected = 4
    for start, end, h, xmin, wmax, eps in ranges:
        assert start == expected
        x, w, epsilon = map(F, (xmin, wmax, eps))
        assert 0 < x < 1 and 0 < w <= 1 and 0 < epsilon < 1
        assert 2 <= h <= start - 2
        assert min(F(1), log_upper / (1 - F(1, start) - F(1, start**2))) <= w
        factorial_factor = 1 - F(1, factorial(start - 1))
        if end is not None:
            assert start <= end
            assert x <= log_lower * end / (end - 1)
            jmax = end
            fraction = F(start - h - 1, start - 1)
            expected = end + 1
        else:
            # h = ceil(j/6) >= 4; j <= 6h and h <= (j+5)/6.
            assert (start + 5) // 6 == h
            assert x <= log_lower
            assert factorial_factor >= F(".999")
            factorial_factor = F(".999")
            jmax = 6*h
            fraction = F(47, 60)
            assert 1 - F(start + 5, 6*(start - 1)) >= fraction
            # The ratio for 6h w^h/(h+1)! is at most the next bound.
            # The remaining factor 1/(1-w/(h+2)) also decreases.
            assert F(h + 1, h) * w / (h + 2) < 1
            expected = None
        bound = jmax * w**h / ((1 + w) * factorial(h + 1)
                               * (1 - w / (h + 2)) * factorial_factor)
        assert bound <= epsilon
        q = (1 - x) / (x * (1 - epsilon))
        assert q <= min(F(1, 2), fraction / short)
        print(f"j={start}..{end or 'infinity'}  tail<={bound}  q<={q}")
    assert expected is None


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run this checker with assertions enabled.")
    check_bounds()
