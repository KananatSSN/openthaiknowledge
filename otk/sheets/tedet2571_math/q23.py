"""ข้อ 23 — 5(6a + 3b) = 4(7a + 4b) gives b = 2a and 27a buns.

``check`` tries the numbers of each day; t and u are the bounds 70 and 100."""
PARAMS = {'t': 70, 'u': 100}
ANSWER = 81
VARIANTS = [{'t': 100, 'u': 120}]


def solve(t=70, u=100):
    n = -(-t // 27) * 27
    return n if n < u else None


def check(t=70, u=100):
    out = {13 * a + 7 * b for a in range(1, 20) for b in range(1, 40) if (6 * a + 3 * b) * 5 == (7 * a + 4 * b) * 4 and t <= 13 * a + 7 * b < u}
    return out.pop() if len(out) == 1 else None

