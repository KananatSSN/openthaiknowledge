"""ข้อ 8 — The bases differ, so the powers do not join; none of the four expressions equals πᵉ · e^π ≈ 519.9.

``check`` compares the values; same = True puts the base eπ in both factors."""
from math import e, pi

PARAMS = {'same': False}
ANSWER = 'ไม่มี'
VARIANTS = [{'same': True}]


def solve(same=False):
    return '(eπ)^(e + π)' if same else 'ไม่มี'


def check(same=False):
    value = (e * pi) ** e * (e * pi) ** pi if same else pi ** e * e ** pi
    options = {'1': 1, '(eπ)^(eπ)': (e * pi) ** (e * pi), '(eπ)^(e + π)': (e * pi) ** (e + pi), '(e + π)^(eπ)': (e + pi) ** (e * pi)}
    return ', '.join(k for k, v in options.items() if abs(v / value - 1) < 1e-9) or 'ไม่มี'
