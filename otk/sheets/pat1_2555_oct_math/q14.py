"""ข้อ 14 — the corners are (3, 0), (5, 0), (10, 10) and (6/5, 6/5). P is largest at (10, 10): 70, true. It is smallest at (6/5, 6/5), 8.4,
and x − y = 0 there, not 3: wrong.

P = ``p``x + ``q``y; ``top`` is the 70 and ``gap`` the 3. The answer is (ก, ข). ``check`` scans a grid of fifths."""
from fractions import Fraction

PARAMS = {'p': 3, 'q': 4, 'top': 70, 'gap': 3}
ANSWER = (True, False)
VARIANTS = [{'q': 5}, {'gap': 0}, {'p': 1, 'top': 50}]


def solve(p, q, top, gap):
    corners = ((Fraction(3), Fraction(0)), (Fraction(5), Fraction(0)), (Fraction(10), Fraction(10)), (Fraction(6, 5), Fraction(6, 5)))
    P = lambda c: p * c[0] + q * c[1]
    low = min(corners, key=P)
    return P(max(corners, key=P)) == top, low[0] - low[1] == gap


def check(p, q, top, gap):
    points = [(x, y) for x in range(0, 61) for y in range(0, x + 1) if 2 * x + 3 * y >= 30 and 2 * x - y <= 50]
    values = {pt: p * pt[0] + q * pt[1] for pt in points}
    low = min(values.values())
    return max(values.values()) == 5 * top, all(x - y == 5 * gap for (x, y), v in values.items() if v == low)
