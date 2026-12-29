"""ข้อ 23 — with t = 5ˣ: t² + 11 ≤ 12t − 9 gives 2 ≤ t ≤ 10, the other sign gives nothing, so a + b = log₅ 20.

The answer is 5^(a + b). ``check`` tests t on a fine grid with the inequality as printed."""
PARAMS = {'c': 11, 'm': 12, 'k': 9}
ANSWER = 20
VARIANTS = [{'m': 9}, {'c': 26}]


def solve(c=11, m=12, k=9):
    # t² − mt + c + k ≤ 0 has the product of its roots c + k; the other sign needs t² + mt + c − k ≤ 0
    assert m * m > 4 * (c + k) and c > k
    return c + k


def check(c=11, m=12, k=9):
    good = [i for i in range(1, 100 * m) if i * i + 10000 * c <= abs(100 * m * i - 10000 * k)]
    return good[0] * good[-1] / 10000
