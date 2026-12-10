"""ข้อ 24 — a 5 m × 6 m room takes 25 × 5 = 125 tiles of 20 × 120 cm; at 10 a box that is 12.5, so 13 boxes.

The answer is the boxes. The kku23631_math solver with this paper's room and tiles."""

from otk.sheets.kku23631_math.q25 import check, solve  # noqa: F401

PARAMS = {'floor': (500, 600), 'tile': (20, 120), 'per_box': 10}
ANSWER = 13
VARIANTS = [{'per_box': 8}, {'floor': (600, 600)}, {'floor': (300, 480), 'per_box': 6}]
