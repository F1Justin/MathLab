"""Threshold-three initial comparisons for the rightmost-root argument."""

from math import comb, gcd


def negative_remainder(dividend, divisor):
    """An integer positive multiple of -rem(dividend, divisor)."""
    residual = list(dividend)
    assert divisor[-1] > 0
    while len(residual) >= len(divisor):
        shift = len(residual) - len(divisor)
        leading = residual[-1]
        residual = [a * divisor[-1] for a in residual]
        for k, value in enumerate(divisor):
            residual[k + shift] -= leading * value
        while residual and residual[-1] == 0:
            residual.pop()
        content = gcd(*residual)
        if content > 1:
            residual = [v // content for v in residual]
    return [-v for v in residual]


def check_start(stop=49):
    rows = [[1]]
    for n in range(1, stop + 1):
        row = [0] * (1 + n // 3)
        for h in range(1, n + 1):
            weight = comb(n - 1, h - 1)
            for k, value in enumerate(rows[n - h]):
                row[k + (h >= 3)] += weight * value
        assert min(row) > 0
        newer, older = row, rows[-1]
        assert len(newer) - len(older) in (0, 1)
        while len(older) > 1:
            newer, older = older, negative_remainder(newer, older)
            assert len(older) == len(newer) - 1 and older[-1] > 0, n
        rows.append(row)
    print(f"ordinary cutoff 3, strict adjacent comparisons through row {stop}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    check_start()
