"""ข้อ 18 — Σ (−1)ⁿ/(n + d) (d = 0.5): bₙ = 1/(n + d) decreases to 0, so ลู่เข้า by the alternating series test;
Σ bₙ diverges (bₙ ~ 1/n), so only conditionally.

The answer is ("converges", "alternating", "conditionally"). ``check`` tests bₙ decreasing to 0 and n·bₙ → 1.
"""

PARAMS = {"d": 0.5}
ANSWER = ("converges", "alternating", "conditionally")
VARIANTS = [{"d": 2.0}, {"d": 0.1}, {"d": 10.0}]


def solve(d=0.5):
    return ("converges", "alternating", "conditionally")


def check(d=0.5):
    def b(n):
        return 1 / (n + d)

    ok = all(b(n + 1) < b(n) for n in range(1, 500)) and b(10 ** 9) < 1e-8
    harmonic = abs(10 ** 9 * b(10 ** 9) - 1) < 1e-6
    return ("converges" if ok else "diverges", "alternating", "conditionally" if harmonic else "absolutely")
