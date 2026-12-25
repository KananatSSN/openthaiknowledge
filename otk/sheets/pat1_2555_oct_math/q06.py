"""ข้อ 6 — f(0) = f(−5 + 5) = −125 − 25 − 10 = −160 and g(x + 4) = 2x − 1, g(0) = −9: −151, so (ก) is wrong. g(y) = 2y − 9, so 2f(x) = 4,
f(x) = 2: u³ − u² + 2u = 2 at u = 1, x = 6, whole: (ข) is wrong.

``bound`` is the −169 and ``k`` the 5 added to (g ∘ f)(x). The answer is (ก, ข). ``check`` builds f and g from the rules."""
PARAMS = {'bound': -169, 'k': 5}
ANSWER = (False, False)
VARIANTS = [{'bound': -150}, {'k': 6}, {'bound': 0, 'k': 1}]


def solve(bound, k):
    want = (9 - k) / 2                                    # u³ − u² + 2u rises, so one u at most
    lo, hi = -100, 100
    while lo < hi:
        m = (lo + hi) // 2
        lo, hi = (lo, m) if m ** 3 - m * m + 2 * m >= want else (m + 1, hi)
    return -160 + 9 < bound, lo ** 3 - lo * lo + 2 * lo != want


def check(bound, k):
    f = {x + 5: x ** 3 - x * x + 2 * x for x in range(-60, 60)}
    g = lambda y: next(2 * x - 1 for x in (y - 4,) if x + 4 == y)
    return f[0] - g(0) < bound, not any(g(v) + k == 0 for v in f.values())
