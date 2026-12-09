"""ข้อ 1 — a * b is the remainder of ab on division by 4; of the options only 5, 5 gives 1 (25 = 6·4 + 1): option 3.

The answer is the option's pair. ``check`` takes the remainder by repeated subtraction.
"""

PARAMS = {"options": ((7, 4), (5, 6), (5, 5), (7, 6), (7, 5)), "m": 4, "r": 1}
ANSWER = (5, 5)
VARIANTS = [{"r": 0}, {"r": 3}, {"m": 3, "r": 2}]


def _pick(hits):
    return hits[0] if len(hits) == 1 else None


def solve(options=((7, 4), (5, 6), (5, 5), (7, 6), (7, 5)), m=4, r=1):
    return _pick([o for o in options if o[0] * o[1] % m == r])


def check(options=((7, 4), (5, 6), (5, 5), (7, 6), (7, 5)), m=4, r=1):
    def rem(n):
        while n >= m:
            n -= m
        return n
    return _pick([o for o in options if rem(sum([o[0]] * o[1])) == r])
