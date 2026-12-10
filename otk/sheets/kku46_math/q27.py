"""ข้อ 27 — five sorted values with median 62 and mode 68 end 68, 68; the mean 61 makes the first two add to 107 and, 5 apart, 51 and 56:
range 17.

The answer is the range. The kku23631_math solver with this paper's numbers."""

from otk.sheets.kku23631_math.q27 import check, solve  # noqa: F401

PARAMS = {'mean': 61, 'median': 62, 'mode': 68, 'gap': 5}
ANSWER = 17
VARIANTS = [{'mean': 63}, {'gap': 7}, {'gap': 3}]
