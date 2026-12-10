"""ข้อ 15 — as MWIT 2567 round 1 (8353), solved there: three positive integers summing to 26, two with product 48, the product of all three divisible by 5: only 4, 10, 12 (4·12 = 48),
so the largest minus the smallest is 8 (option 3)."""

from otk.sheets.mwit8353_math.q15 import check, solve  # noqa: F401

PARAMS = {'S': 26, 'P': 48, 'd': 5}
ANSWER = 8
VARIANTS = [{'S': 20}, {'P': 36, 'S': 22}, {'d': 7, 'S': 21}]
