"""ข้อ 28 — the coefficients are below 100, so they are the pairs of digits 6, 23, 07, 15, 29, 08 (sum 88): 8 − 29 + 15 − 7 + 23 − 6 = 4.

``value`` is p(100). ``solve`` divides; ``check`` reads the digits and tests p(100)."""
PARAMS = {'value': 62307152908}
ANSWER = 4
VARIANTS = [{'value': 10203}, {'value': 5010101}, {'value': 440710}]


def solve(value):
    total, sign = 0, 1
    while value:
        value, c = divmod(value, 100)
        total += sign * c
        sign = -sign
    return total


def check(value):
    s = str(value)
    s = '0' * (len(s) % 2) + s
    p = [int(s[i:i + 2]) for i in range(0, len(s), 2)]
    at = lambda x: sum(c * x ** (len(p) - 1 - i) for i, c in enumerate(p))
    assert at(100) == value and min(p) > 0 and at(1) < 100
    return at(-1)
