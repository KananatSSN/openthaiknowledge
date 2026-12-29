"""ข้อ 18 — 1 misses 5π/6; 2 misses π and takes 3π/2, where tan is undefined.

``check`` tests one turn in steps of π/6."""
from math import cos, pi, sin, tan

PARAMS = {'full': False}                        # statement 1 with 5π/6 + 2nπ added
ANSWER = 'ไม่มี'
VARIANTS = [{'full': True}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(full=False):
    return _label(full, False)


def check(full=False):
    A = range(12)
    one = {k for k in A if abs(cos(k * pi / 3) - sin(k * pi / 6)) < 1e-9}
    two = {k for k in A if k not in (3, 9) and abs(tan(k * pi / 6) * (sin(k * pi / 6) + 1)) < 1e-9}
    return _label(one == ({1, 5, 9} if full else {1, 9}), two == {0, 9})
