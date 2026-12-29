"""ข้อ 20 — f₃(27)/f₂(26) = 27, and f₁(27) = 27 · 26 = 702.

``check`` multiplies the factors."""
PARAMS = {'n': 27}
ANSWER = 702
VARIANTS = [{'n': 26}]


def solve(n=27):
    return n * (n - 1)


def check(n=27):
    def f(a, m):
        value = 1
        for k in range(a + 1):
            value *= m - k
        return value
    q, r = divmod(f(3, n), f(2, n - 1))
    assert r == 0
    return f(1, q)
