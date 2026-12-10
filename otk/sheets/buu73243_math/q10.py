"""ข้อ 10 — 1/4 − 1/9 + 1/14 − … = Σ(−1)^{n+1}/(5n − 1)^p (p = 1): the terms decrease to 0 (converges by the alternating series
test) but Σ1/(5n − 1) diverges: ลู่เข้าอย่างมีเงื่อนไข.

The answer is "absolute", "conditional" or "diverges" (buu73240 ``_alt``).
"""

from otk.sheets.buu73240_math._alt import verdict, verdict_numeric

PARAMS = {"p": 1.0}
ANSWER = "conditional"
VARIANTS = [{"p": 2.0}, {"p": 0.5}, {"p": 0.0}]


def solve(p=1.0):
    return verdict(p)


def check(p=1.0):
    return verdict_numeric(lambda x: 1 / (5 * x - 1) ** p)
