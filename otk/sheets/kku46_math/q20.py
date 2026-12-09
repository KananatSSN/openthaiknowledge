"""ข้อ 20 — a quarter of a circle of radius 24 rolls into a cone of slant 24 and base radius 6: h = √(24² − 6²) = 6√15.

The answer is h. The kku23631_math solver with this paper's radius."""

from otk.sheets.kku23631_math.q23 import check, solve  # noqa: F401

PARAMS = {'R': 24, 'parts': 4}
ANSWER = 6 * 15 ** 0.5
VARIANTS = [{'parts': 2}, {'R': 20}, {'R': 36, 'parts': 3}]
TOL = 1e-9
