"""ข้อ 11 — −1 + 1 + 1.

``check`` follows the parity of the exponents; c is the 3 of the last exponent n + 3."""
PARAMS = {'c': 3}
ANSWER = 1
VARIANTS = [{'c': 4}]


def solve(c=3):
    v = {(-1) ** (n + 1) * (-1) ** n + 1 ** (2 * n) - (-1) ** (n + 2) * (-1) ** (n + c) for n in range(1, 50)}
    return v.pop() if len(v) == 1 else None


def check(c=3):
    # the exponents add up to 2n + 1 and 2n + 2 + c
    first = -1
    last = -1 if (2 + c) % 2 else 1
    return first + 1 - last

