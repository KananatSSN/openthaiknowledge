"""ข้อ 51 — units 3, 5, 7: 9 · 10 · 3 = 270; units 1, 9 with hundreds 2, 3, 5, 7: 4 · 10 · 2 = 80.

``check`` tests every number."""
PARAMS = {'odd': True}
ANSWER = 350
VARIANTS = [{'odd': False}]


def solve(odd=True):
    # even numbers: units 2, or 0, 4, 6, 8 with a prime in the hundreds
    return 9 * 10 * 3 + 4 * 10 * 2 if odd else 9 * 10 * 1 + 4 * 10 * 4


def check(odd=True):
    prime = '2357'
    return sum((n % 2 == 1) == odd and (str(n)[2] in prime or str(n)[0] in prime) for n in range(101, 999))
