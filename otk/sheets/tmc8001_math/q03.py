"""ข้อ 3 — Both graphs pass through (0, 1), so T ∩ M is not empty.

``check`` looks for a common point by the sign of the difference; s is the sign put before 2564^(−x)."""
PARAMS = {'s': 1}
ANSWER = 'T ∩ M ≠ ∅'
VARIANTS = [{'s': -1}]


def solve(s=1):
    return 'T ∩ M ≠ ∅' if s > 0 else 'T ∩ M = ∅'


def check(s=1):
    d = [2564 ** (k / 100) - s * 2564 ** (-k / 100) for k in range(-300, 301)]
    return 'T ∩ M ≠ ∅' if min(d) <= 0 <= max(d) else 'T ∩ M = ∅'
