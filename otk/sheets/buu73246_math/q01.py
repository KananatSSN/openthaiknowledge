"""ข้อ 1 — aₙ = (−1)^{n+1}(5n − 2)/(−3n + 23): |aₙ| → 5/3 ≠ 0 and the sign alternates, so the even and odd terms tend to
∓5/3: ลู่ออก. The answer is ("diverges", 5/3), the limit of |aₙ|.

``check`` evaluates consecutive terms far out (``_conv``).
"""

from ._conv import far

PARAMS = {"p": 5.0, "q": 2.0, "r": -3.0, "s": 23.0}
ANSWER = ("diverges", 5 / 3)
VARIANTS = [{"p": 1.0}, {"r": -1.0}, {"p": 2.0, "s": 7.0}]
TOL = 1e-5


def solve(p=5.0, q=2.0, r=-3.0, s=23.0):
    return ("diverges", abs(p / r))


def check(p=5.0, q=2.0, r=-3.0, s=23.0):
    def a(n):
        return (-1) ** (n + 1) * (p * n - q) / (r * n + s)

    even, odd = far(a), far(a, 10 ** 9 + 1)
    return ("diverges" if abs(even - odd) > 1e-3 else "converges", abs(odd))
