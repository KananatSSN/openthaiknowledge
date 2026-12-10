"""ข้อ 1.12 — BD = x, AD = 3x − 1, AB = 3x + 1: (3x − 1)² + x² = (3x + 1)² gives x = 12, so the area is x(3x − 1) = 420.

Generalised to AD = px − q, AB = px + q (p = 3, q = 1); x = 4pq. ``check`` scans integer x."""

PARAMS = {'p': 3, 'q': 1}
ANSWER = 420
VARIANTS = [{'q': 2}, {'p': 2}, {'p': 4, 'q': 1}]
NOTE = "The printed 'BC ยาว 2X' is read as 2x."


def solve(p=3, q=1):
    x = 4 * p * q
    return x * (p * x - q)


def check(p=3, q=1):
    for x in range(1, 10000):
        if (p * x - q) ** 2 + x * x == (p * x + q) ** 2:
            return x * (p * x - q)
    return None
