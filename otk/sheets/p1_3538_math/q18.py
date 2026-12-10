"""ข้อ 18 — A + A + 7 = 17 gives A + A = 10, so A = 5 (option 2).

The answer is A in A + A + c = total. ``check`` tries values."""

PARAMS = {'c': 7, 'total': 17}
ANSWER = 5
VARIANTS = [{'total': 19}, {'c': 1}, {'c': 4, 'total': 22}]


def solve(c=7, total=17):
    q, r = divmod(total - c, 2)
    return q if r == 0 else None


def check(c=7, total=17):
    hits = [a for a in range(100) if a + a + c == total]
    return hits[0] if len(hits) == 1 else None
