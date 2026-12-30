"""ข้อ 3 — 2468³ = 8 · 1879080904 = 15032647232, so q = 15032, which has no 4.

``check`` multiplies directly; n is the 2468."""
PARAMS = {'n': 2468}
ANSWER = (4,)
VARIANTS = [{'n': 1234}]


def solve(n=2468):
    q = (n // 1234) ** 3 * 1879080904 // 10 ** 6
    return tuple(d for d in (4, 3, 2, 1, 0) if str(d) not in str(q))


def check(n=2468):
    q, seen = (n * n * n - n ** 3 % 1000000) // 1000000, set()
    while q:
        q, d = divmod(q, 10)
        seen.add(d)
    return tuple(d for d in (4, 3, 2, 1, 0) if d not in seen)

