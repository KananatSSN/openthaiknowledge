"""ข้อ 5 — A ∩ B = {−3, −2, 1, 2, 3}, and only option 4 has these first members and values in B.

``check`` applies the definitions to each pair."""
PARAMS = {'k': 8}                               # |x² − 2| < k
ANSWER = '4'
VARIANTS = [{'k': 3}]
_O = (((-3, 1), (-2, 2), (-1, 3), (1, 4), (2, 5)), ((-3, 0), (-2, 1), (1, -1), (2, -2), (3, -3)),
      ((-3, 1), (0, 2), (1, 1), (2, 3), (3, 4)), ((-3, 1), (-2, 4), (1, 5), (2, 2), (3, 1)))


def solve(k=8):
    dom = [x for x in range(-9, 10) if 2 - k < x * x < 2 + k and x not in (-1, 0)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if [a for a, _ in o] == dom and all(b > 0 or b < -1 for _, b in o)) or 'ไม่มี'


def check(k=8):
    def in_b(x):
        return x != 0 and 1 + 1 / x > 0
    both = {x for x in range(-20, 21) if abs(x * x - 2) < k and in_b(x)}
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if {a for a, _ in o} == both and len(o) == len(both) and all(in_b(b) for _, b in o)) or 'ไม่มี'
