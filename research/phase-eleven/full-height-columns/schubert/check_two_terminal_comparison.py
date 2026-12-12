"""Integer check of the one remaining comparison for two Schubert row extensions."""

from math import comb

from check_all_rank_rows import contribution, linear, strict


def forced_pair(n, width):
    return linear(*(
        (comb(width + 2, m + 2), linear(
            (comb(n, m + 1), contribution(n, 0)),
            (-1, contribution(n, m + 1))))
        for m in range(n)
    ))


def stripped_middle(n, width, short):
    difference = linear(
        *((comb(width, m), contribution(n + 1, m)) for m in range(1, n + 1)),
        *((-comb(short, m), contribution(n + 1, m, True)) for m in range(1, n + 1)),
    )
    quotient = []
    for coefficient in reversed(difference):
        quotient.append(coefficient + (quotient[-2] if len(quotient) >= 2 else 0))
    assert quotient[-2:] == [0, 0]
    return tuple(quotient[-3::-1])


def verify():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for n in range(2, 13):
        for width in range(1, 9):
            y = forced_pair(n, width)
            for short in range(width + 1):
                strict(y, stripped_middle(n, width, short), n)
    print("Two-terminal comparison verified for 2 <= n <= 12, 1 <= W <= 8, all first extensions.")


if __name__ == "__main__":
    verify()
