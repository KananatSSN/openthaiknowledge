"""ข้อ 16 — A = {−5, −4, −3, −1, 0, 1, 2, 4} with sum −6 and B = {−3, 1, 2, 3, 4, 5} with sum 12: only the second statement holds.

``check`` tests every whole number; c is the 5 in |x + 4| − 5."""
from fractions import Fraction

PARAMS = {'c': 5}
ANSWER = 'ข'
VARIANTS = [{'c': 6}]


def solve(c=5):
    # A never changes and fails its two statements; B = {−3} ∪ {c − 4, …, 5}
    total = -3 + sum(range(c - 4, 6))
    return 'ข' if total == 12 else 'ไม่มี'


def check(c=5):
    A = [x for x in range(-50, 51) if x not in (-2, 3) and Fraction((x - 4) ** 4 * (x + 5) ** 5, (x + 2) ** 2 * (x - 3) ** 3) <= 0]
    B = [x for x in range(-3, 6) if (x + 3) ** 0.5 * (abs(x + 4) - c) >= 0]
    good = (sum(A) == -10, sum(B) == 12, max(A) == 2, min(B) == 1)
    return ', '.join(k for k, ok in zip('กขคง', good) if ok) or 'ไม่มี'
