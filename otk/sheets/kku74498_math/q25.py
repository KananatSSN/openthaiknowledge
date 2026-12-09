"""ข้อ 25 — AC = 1, BC = 3√2, AB = 5: cos C = (1 + 18 − 25)/(2·1·3√2) = −1/√2, C = 135°.

The answer is ∠ACB. The kku30593_math solver with these sides."""

from otk.sheets.kku30593_math.q19 import check, solve  # noqa: F401

PARAMS = {'ac': 1.0, 'bc2': 18, 'ab': 5.0}
ANSWER = 135.0
VARIANTS = [{'ab': 4.0}, {'ab': 4.5}, {'ac': 2.0, 'ab': 5.0}]
TOL = 1e-9
