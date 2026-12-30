"""ข้อ 30 — The way from M to N is 2a with BC in its middle; the third visit comes after 5a = 90.

``check`` unfolds the four faces; t is the 45 seconds."""
from fractions import Fraction
from math import sqrt

PARAMS = {'t': 45}
ANSWER = 18
VARIANTS = [{'t': 35}]


def solve(t=45):
    return Fraction(2 * t, 5)


def check(t=45):
    h = sqrt(3) / 2
    # the strip ADC, ACB, CBF, BFE for a = 1
    D, C, F = complex(0, h), complex(1, h), complex(2, h)
    A, B, E = 0.5 + 0j, 1.5 + 0j, 2.5 + 0j
    M, N = (A + D) / 2, (E + F) / 2
    assert abs(M.imag - N.imag) < 1e-12 and 0 < M.imag < h
    cut = C + (B - C) * ((C.imag - M.imag) / C.imag)
    one, whole = abs(cut - M), abs(N - M)
    third = 2 * whole + one
    return round(2 * t / third, 9)
