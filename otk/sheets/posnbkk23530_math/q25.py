"""ข้อ 25 — B (non-negative solutions of x + 2y + 3z = 12) has 19 members and A (positive) has 7; A ⊂ B, so they differ by 12.

The answer is |B| − |A| for the right side T. ``solve`` counts A by shifting to x + 2y + 3z = T − 6; ``check`` lists both."""

PARAMS = {'T': 12}
ANSWER = 12
VARIANTS = [{'T': 10}, {'T': 15}, {'T': 20}]


def solve(T=12):
    def cnt(m):
        return sum(1 for z in range(m // 3 + 1) for y in range((m - 3 * z) // 2 + 1)) if m >= 0 else 0
    return cnt(T) - cnt(T - 6)


def check(T=12):
    B = {(x, y, z) for x in range(T + 1) for y in range(T + 1) for z in range(T + 1) if x + 2 * y + 3 * z == T}
    A = {t for t in B if min(t) > 0}
    return len(B - A)
