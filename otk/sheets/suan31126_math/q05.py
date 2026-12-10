"""ข้อ 5 — Sophon has 64 and Kamol 68 = 85% of 80 (statement 1); Kamol has 4 more, they total 132, and they differ.

The answer is the true statement. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'full': 80, 'pct': 80, 'k': 68}
ANSWER = 1
VARIANTS = [{'k': 60}, {'pct': 90}, {'k': 64}]


def solve(full=80, pct=80, k=68):
    s = Fraction(full * pct, 100)
    sts = [Fraction(100 * k, full) == 85, s - k == 4, s + k == 135, s == k]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)


def check(full=80, pct=80, k=68):
    s = full * pct / 100
    sts = [abs(k / full * 100 - 85) < 1e-9, abs(s - k - 4) < 1e-9, abs(s + k - 135) < 1e-9, abs(s - k) < 1e-9]
    ok = [i + 1 for i, s in enumerate(sts) if s]
    return ok[0] if len(ok) == 1 else (tuple(ok) if ok else 0)
