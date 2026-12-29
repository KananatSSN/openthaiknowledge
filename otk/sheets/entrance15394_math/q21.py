"""ข้อ 21 — sin(π + φ) = −1 needs φ = π/2, so x² = 1/2 and x = ±1/√2: both are in set 3 only.

``check`` tries every listed number in the equation."""
from math import acos, pi, sin, sqrt

PARAMS = {'c': 0.5}                             # cos⁻¹(x² − c)
ANSWER = '3'
VARIANTS = [{'c': 0.25}]
_S = ([2 ** (-k / 2) for k in range(1, 9)], [0] + [2 ** (-k / 2) for k in range(2, 9)],
      [0] + [s * k / sqrt(2) for k in (1, 3, 5) for s in (1, -1)], [0] + [s * 2.0 ** -k for k in (1, 2, 3) for s in (1, -1)])


def _pick(r):
    return ', '.join(str(i) for i, s in enumerate(_S, 1) if all(any(abs(x - y) < 1e-9 for y in s) for x in r))


def solve(c=0.5):
    return _pick((sqrt(c), -sqrt(c)))


def check(c=0.5):
    r = []
    for x in {round(s * y, 12) for q in _S for y in q for s in (1, -1)}:
        if abs(x * x - c) <= 1 and abs(acos(max(-1, sin(pi + acos(x * x - c)))) - pi) < 1e-5:
            r.append(x)
    return _pick(r) if r else None
