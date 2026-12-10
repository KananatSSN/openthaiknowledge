"""ข้อ 28 — legs : base = 13 : 24 with perimeter 300: sides 78, 78, 144; height √(78² − 72²) = 30, area 2160.

The answer is the area. The kku23631_math solver with this paper's ratio."""

from otk.sheets.kku23631_math.q19 import check, solve  # noqa: F401

PARAMS = {'ratio': (13, 24), 'perim': 300}
ANSWER = 2160.0
VARIANTS = [{'perim': 100}, {'ratio': (5, 6), 'perim': 48}, {'ratio': (13, 10), 'perim': 108}]
TOL = 1e-9
