"""ข้อ 21 — A + C = 9, A − C = 1, C ÷ B = B: A = 5, C = 4, B = 2, and A − 2B + C = 5.

The answer is A − 2B + C. ``check`` searches positive whole A, B, C."""

PARAMS = {'s': 9, 'd': 1}
ANSWER = 5
VARIANTS = [{'s': 11, 'd': 7}, {'s': 13, 'd': 5}, {'s': 37, 'd': 1}]


def solve(s=9, d=1):
    A, C = (s + d) // 2, (s - d) // 2
    B = int(C ** 0.5)
    return A - 2 * B + C if B * B == C else None


def check(s=9, d=1):
    hits = [A - 2 * B + C for A in range(1, 50) for B in range(1, 50) for C in range(1, 50) if A + C == s and A - C == d and C == B * B]
    return hits[0] if len(hits) == 1 else None
