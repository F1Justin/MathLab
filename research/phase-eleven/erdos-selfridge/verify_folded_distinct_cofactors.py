"""Exact first-digit partitions for distinct cofactors of folded pairs."""

from fractions import Fraction as F

from verify_folded_prime_unions import cofactor_types


def surviving_weight(items):
    """Largest union-weight sum left by deleting the heaviest of four groups."""
    groups = []
    best = F(0)

    def visit(index):
        nonlocal best
        if index == len(items):
            weights = [1-complement+extra for complement, extra in groups]
            best = max(best, sum(weights)-max(weights))
            return

        weight, is_prime = items[index]
        seen = set()
        for j, (complement, extra) in enumerate(groups):
            if (complement, extra) in seen:
                continue
            seen.add((complement, extra))
            if is_prime:
                groups[j] = (complement*(1-weight), extra)
            else:
                groups[j] = (complement, extra+weight)
            visit(index+1)
            groups[j] = complement, extra

        if len(groups) < 4:
            groups.append((1-weight, F(0)) if is_prime else (F(1), weight))
            visit(index+1)
            groups.pop()

    visit(0)
    return best


def contribution_bound(primes, composites, count, prime_count):
    items = sorted(
        [(w, True) for w in primes[:prime_count]]
        + [(w, False) for w in composites[:count-prime_count]],
        reverse=True,
    )
    deep = sum(w for w, _ in items)-items[0][0]
    return surviving_weight(items)/3+deep/6


def main():
    primes, composites = cofactor_types(9)
    for count, prime_limit, label in (
        (8, 8, "at most eight cofactors"),
        (9, 6, "at most nine cofactors, of which at most six are prime"),
    ):
        values = [contribution_bound(primes, composites, count, t)
                  for t in range(prime_limit+1)]
        bound = max(values)
        assert bound < F(261, 1000)
        print(f"{label}: mass <= {bound}, attained by the bound with "
              f"{values.index(bound)} prime weights")


if __name__ == "__main__":
    main()
