"""Compare renewal with enumeration on every mask of ranks 1 through 8."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb


def paths_by_mask(rank):
    counts = [Counter() for _ in range(1 << (rank - 1))]
    for steps in product((-1, 0, 1), repeat=rank):
        height = 0
        allowed = 0
        for time, step in enumerate(steps, 1):
            height += step
            if height < 0:
                break
            if height > 0 and time < rank:
                allowed |= 1 << (time - 1)
        else:
            if height == 0:
                for mask in range(len(counts)):
                    if mask & allowed == mask:
                        counts[mask][steps.count(1)] += 1
    return counts


def first_returns(rank, s):
    half_power = [Fraction(1)]
    for j in range(1, rank + 1):
        half_power.append(half_power[-1] * Fraction(2 * j - 3, 2 * j))
    returns = [0, (1 + s) / 2]
    for j in range(2, rank + 1):
        returns.append(
            -sum(half_power[k] * half_power[j-k] * s**k for k in range(j + 1)) / 2
        )
    return returns


def endpoints(rank, mask, returns):
    values = [1]
    for j in range(1, rank + 1):
        value = sum(values[i] * returns[j-i] for i in range(j))
        values.append(0 if j in mask else value)
    return values


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to enable the checks.")
    masks = 0
    for rank in range(1, 9):
        for bits, counts in enumerate(paths_by_mask(rank)):
            mask = {i for i in range(1, rank) if bits & (1 << (i - 1))}
            reverse = {rank - i for i in mask}
            midpoint = rank // 2
            bound = min(mask) * (rank - max(mask)) if mask else comb(rank, 2)
            assert counts[1] == bound, (rank, mask)
            for s in (Fraction(-1), Fraction(-1, 3), Fraction(0), Fraction(1, 4)):
                returns = first_returns(rank, s)
                left = endpoints(rank, mask, returns)
                right = endpoints(rank, reverse, returns)
                direct = sum(
                    count * ((1+s)/2)**(rank-2*k) * ((1-s)**2/16)**k
                    for k, count in counts.items()
                )
                middle = sum(
                    left[i] * right[j] * returns[rank-i-j]
                    for i in range(midpoint + 1)
                    for j in range(rank - midpoint)
                )
                assert direct == left[rank] == middle, (rank, mask, s)
            masks += 1
    print(f"{masks} masks: exact path, first-return, midpoint and one-arc counts agree.")


if __name__ == "__main__":
    main()
