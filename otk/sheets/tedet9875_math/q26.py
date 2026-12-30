"""ข้อ 26 — c = 4 and a + b = 12.

``check`` tries all boxes; e is the sum for the small boxes."""
PARAMS = {'e': 160}
ANSWER = 168
VARIANTS = [{'e': 168}]


def solve(e=160):
    c = (e - 8 * 16) // 8
    return max(2 * (a * (16 - c - a) + 16 * c - c * c) for a in range(1, 16 - c))


def check(e=160):
    return max(2 * (a * b + b * c + a * c) for a in range(1, 15) for b in range(1, 16 - a) for c in [16 - a - b] if c > 0 and 8 * a + 8 * b + 16 * c == e)

