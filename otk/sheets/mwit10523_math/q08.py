"""ข้อ 8 — as in the 8519 recollection of the same paper: parallelogram with A, B on top and C, D below (named round as A, B, D, C in the picture), AF : FC = DE : EB = 1 : 2 on the two
sides, O the midpoint of AB, H = CO ∩ FE: the quadrilateral with corners O, H, E, B has 29/84 of the area (for every parallelogram), so
b − a = 55."""

from otk.sheets.mwit8519_math.q08 import check, solve  # noqa: F401

PARAMS = {'p': 1, 'q': 2}
ANSWER = 55
VARIANTS = [{'p': 1, 'q': 1}, {'p': 2, 'q': 1}, {'p': 1, 'q': 3}]
NOTE = "The corners are taken in the order O, H, E, B (a simple quadrilateral); the transcriber's coordinates give 29/84 this way."
