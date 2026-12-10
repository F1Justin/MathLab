"""Decide additive seven-colorability of the second reflected-heptagon layer."""

from math import comb
import sys

sys.dont_write_bytecode = True

from verify import difference, multiply, power


N = 6
P = 7
DELTA7 = (-1, 3, 2, 0, 1, -4, 1, 3, 3, -4, -5, -2)
DELTA7_BAR = tuple(sum(a*power(-i)[j] for i, a in enumerate(DELTA7)) for j in range(12))
PI7 = difference(power(0), power(6))
SIGN = (0, 1, 1, 2, 1, 2, 2)


def integral_step(k):
    step = multiply(PI7, PI7)
    for _ in range(abs(k)):
        step = multiply(step, DELTA7 if k >= 0 else DELTA7_BAR)
    denominator = 7**abs(k)
    assert all(a % denominator == 0 for a in step)
    return tuple(a//denominator for a in step)


def local_factor(step, root):
    """Evaluate at root+y modulo (7,y^6)."""
    return tuple(sum(a*comb(i, j)*pow(root, i-j, P)
                     for i, a in enumerate(step) if i >= j) % P for j in range(N))


def shifted_step(step, b, root):
    """Multiply the local step by (1+y/root)^b."""
    factors = [comb(b, i)*pow(root, -i, P) for i in range(N)]
    return tuple(sum(step[j]*factors[i-j] for j in range(i+1)) % P for i in range(N))


def char_values(row):
    """Values on six-digit characters, in ascending base-seven order."""
    translations = [bytes((a+i) % P for a in range(256)) for i in range(P)]
    values = b"\x00"
    for a in row:
        values = b"".join(values.translate(translations[a*b % P]) for b in range(P))
    assert len(values) == P**N
    return values


def signatures(root):
    return [char_values(shifted_step(local_factor(integral_step(k), root), b, root))
            for k in range(-2, 3) for b in range(P)]


def allowed(left_sign, right_sign):
    return bool(left_sign or right_sign) and (
        not left_sign or not right_sign or left_sign == right_sign)


def allowed_right_bits(right):
    result = []
    for left_sign in range(3):
        table = bytes(49 if allowed(left_sign, SIGN[q % P]) else 48 for q in range(256))
        result.append(int(right.translate(table)[::-1], 2))
    return tuple(result)


def normalized_indices():
    """The zero character and one representative of each nonzero scalar class."""
    yield 0
    for leading in range(N):
        for tail in range(P**(N-leading-1)):
            yield P**leading + P**(leading+1)*tail


def unpack(index):
    return tuple(index//P**i % P for i in range(N))


def check():
    left, right = signatures(3), signatures(5)
    allowed_masks = list(map(allowed_right_bits, right))
    total = 0
    for i in normalized_indices():
        total += 1
        candidates = (1 << P**N)-1
        for values, masks in zip(left, allowed_masks):
            candidates &= masks[SIGN[values[i]]]
            if not candidates:
                break
        if candidates:
            j = (candidates & -candidates).bit_length()-1
            left_char, right_char = unpack(i), unpack(j)
            weights = tuple((sum(a*b for a, b in zip(left_char, local_factor(power(r), 3)))
                             + sum(a*b for a, b in zip(right_char, local_factor(power(r), 5)))) % P
                            for r in range(12))
            assert all(sum(a*b for a, b in zip(weights, multiply(integral_step(k), power(j)))) % P
                       for k in range(-2, 3) for j in range(42))
            print("An additive seven-coloring is given by these weights:", weights)
            return
    assert total == 19609
    print(f"No additive seven-coloring. All {total} normalized left characters checked.")


if __name__ == "__main__":
    check()
