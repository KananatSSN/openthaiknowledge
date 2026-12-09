"""ข้อ 9 — polynomials of degree at most 3 in Z₃[x], not all zero: 3⁴ − 1 = 80 (ssru72748 ข้อ 10)."""

from otk.sheets.ssru72748_math.q10 import check, solve  # noqa: F401

PARAMS = {"n": 3, "d": 3}
ANSWER = 80
VARIANTS = [{"n": 2}, {"n": 5, "d": 1}, {"d": 2}]
NOTE = ("The paper prints no answer line to copy; the key gives 80, treating the zero polynomial as having no degree (counting it "
        "gives 81). Recorded as 80.")
