"""ข้อ 43 — f(3 + h) = 4 + h, f(−h) = f(h) = h + 1, and f(−2) = f(f(−1)) = f(2) = 3.

``check`` applies the rule step by step."""
PARAMS = {'s': 3}                               # f(s + h)
ANSWER = 1
VARIANTS = [{'s': 6}]


def solve(s=3):
    return s / 3


def check(s=3):
    def f(x):
        if x < -3:
            return f(abs(x))
        return f(f(x + 1)) if x < 0 else x + 1
    v = [(f(s + h) - f(-h)) / f(-2) for h in (5.5, 7, 12)]
    return v[0] if max(v) - min(v) < 1e-9 else None
