"""ข้อ 13 — ((−1)^{n+1} n/(n + k)) (k = 3): the odd terms tend to 1 and the even terms to −1, so ลู่ออก.

The answer is ("diverges", (1, −1)), the two subsequence limits. ``check`` evaluates far odd and even terms.
"""

PARAMS = {"k": 3.0}
ANSWER = ("diverges", (1.0, -1.0))
VARIANTS = [{"k": 1.0}, {"k": 10.0}, {"k": 0.5}]
TOL = 1e-6


def solve(k=3.0):
    return ("diverges", (1.0, -1.0))


def check(k=3.0):
    def a(n):
        return (-1) ** (n + 1) * n / (n + k)

    odd, even = a(10 ** 9 + 1), a(10 ** 9)
    return ("diverges" if abs(odd - even) > 1e-3 else "converges", (odd, even))
