"""Independent exact prefix lower bound for the covering deficit, using Python 3.9+."""

from functools import lru_cache


def submasks(mask):
    part = mask
    while True:
        yield part
        if part == 0:
            break
        part = (part - 1) & mask


def minimum(height):
    """Each depth has three labels, in order pure, row, column."""
    @lru_cache(maxsize=None)
    def subtree(level, labels, pure, rows, columns):
        if level:
            due = 3 * (level - 1)
            local = (labels >> due) & 7
            pure += local & 1
            rows += (local >> 1) & 1
            columns += (local >> 2) & 1
            labels &= ~(7 << due)

        if level == height:
            assert labels == 0
            if pure:
                return 15 * (pure - 1) + 4 * (rows + columns)
            return rows * columns

        # Order the three children. Each as-yet unused label lies under exactly one.
        def next_cost(assigned):
            return subtree(level + 1, assigned, pure, rows, columns)

        best = None
        for first in submasks(labels):
            remaining = labels ^ first
            first_cost = next_cost(first)
            for second in submasks(remaining):
                total = first_cost + next_cost(second) + next_cost(remaining ^ second)
                if best is None or total < best:
                    best = total
        return best

    return subtree(0, (1 << (3 * height)) - 1, 0, 0, 0)


if __name__ == '__main__':
    for height, expected in enumerate((0, 3, 12), start=1):
        result = minimum(height)
        if result != expected:
            raise ArithmeticError((height, result, expected))
        print(f'height {height}: minimum prefix loss {result}')
