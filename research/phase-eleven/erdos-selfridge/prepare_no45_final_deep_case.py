"""Refine the absorbed-stage costs in the remaining five-prime/deep template."""

from fractions import Fraction as F

from prepare_no45_absorbed_roots import HEAD, HIGH, LOW, ceilings, envelope
from verify_folded_prime_unions import cofactor_types
from verify_mixed_fifteen import caps, odd_primes_through


def rank_bounds():
    before_full = before_uniform = F(1)
    sum_one = sum_two = early_loss = F(0)
    result = []
    for q, cap in caps(list(odd_primes_through(997))).items():
        before_uniform *= 1-F(1, q)
        sum_one += F(1, q)
        sum_two += F(1, q*q)
        nonzero = 1-before_uniform
        tail_four = 1-before_uniform*(F(25, 27)+(sum_one+sum_two)/3)
        delta = 1-1/cap
        threshold = (q-1)*delta
        assert threshold.denominator == 1 and threshold >= 1
        early_loss += cap*F(3)**(1-threshold.numerator)/(q-1)
        assert early_loss < HEAD

        future = (HEAD-early_loss)*max(F(1, q)/tail_four, F(3, q)**2/(2*nonzero))
        future = min(future, 1/cap)
        base = F(2, q-1)
        adapted_cap = lambda a: cap if a >= delta else 1/(1-a)
        gain = [F(0)]
        for count in (1, 2):
            a = base+F(count, q)
            current = cap*(max(F(0), a-delta)-max(F(0), base-delta))
            following = (adapted_cap(a)-adapted_cap(base))*future
            gain.append(before_full*(cap*F(count, q)-current-following))
            assert 0 <= gain[-1] <= cap*F(count, q)
        weight = cap/q
        result.append((weight, gain))
        before_full *= 1-weight
    return sorted(result, reverse=True)


def main():
    ranking = rank_bounds()
    prime, _ = cofactor_types(8)
    assert prime[:5] == [w for w, _ in ranking[:5]]
    print(1)
    print(5, 0, 1)
    print(*(ceilings(w) for w in prime[:5] + [F(1, 14)]))
    for p in (LOW, HIGH):
        for row in envelope(ranking, p)[:5]:
            print(*(ceilings(x) for x in row))


if __name__ == "__main__":
    main()
