"""ข้อ 28 — A is 3, 8, 13 or 18.

``check`` tries B; s is the sum."""
PARAMS = {'s': 321}
ANSWER = 4
VARIANTS = [{'s': 421}]


def solve(s=321):
    return sum((s - 17 * a) % 5 == 0 for a in range(1, (s - 1) // 17 + 1))


def check(s=321):
    return sum(17 * a + 5 * b == s for b in range(1, s // 5 + 1) for a in range(1, s // 17 + 1))

