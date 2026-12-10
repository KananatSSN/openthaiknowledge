"""ข้อ 26 — the same triangle: ½·1·3√2·sin 135° = 3/2.

The answer is the area. The kku30593_math solver with these sides."""

from otk.sheets.kku30593_math.q20 import check, solve  # noqa: F401

PARAMS = {'ac': 1.0, 'bc2': 18, 'ab': 5.0}
ANSWER = 1.5
VARIANTS = [{'ab': 4.0}, {'ab': 4.5}, {'ac': 2.0, 'ab': 5.0}]
TOL = 1e-9
