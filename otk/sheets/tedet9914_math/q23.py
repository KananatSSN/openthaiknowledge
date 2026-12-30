"""ข้อ 23 — 3 of A and 3 of B use everything: 21 + 12 = 33.

``check`` tests all numbers of pieces; e is the 150."""
PARAMS = {'e': 150}
ANSWER = 33
VARIANTS = [{'e': 110}]


def solve(e=150):
    best = 0
    for a in range(5):
        b = min((e - 20 * a) // 30, 9 - 2 * a)
        if b >= 0:
            best = max(best, 7 * a + 4 * b)
    return best


def check(e=150):
    return max(7 * a + 4 * b for a in range(20) for b in range(20) if 20 * a + 30 * b <= e and 2 * a + b <= 9)

