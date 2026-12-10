"""ข้อ 18 — as MWIT 2567 round 1 (8353), solved there: width 54; six equal cells w × h (3 columns, 2 rows), A₂ = 3w × (4h/3) below them, A₃ = 1.5w × 10h/3 on the right: 4.5w = 54
gives w = 12, and the drawn lines total 108 + 14h + 6w = 390 gives h = 15, so A₁ = 180 and ½A₁ = 90."""

from otk.sheets.mwit8353_math.q21 import check, solve  # noqa: F401

PARAMS = {'W': 54, 'L': 390, 'k2': 4, 'k3': 5}
ANSWER = 90.0
VARIANTS = [{'L': 320}, {'W': 45, 'L': 290}, {'W': 52, 'k2': 3, 'k3': 4, 'L': 332}]
TOL = 1e-09
