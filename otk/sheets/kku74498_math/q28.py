"""ข้อ 28 — y = 3x² on [−3, 2]: the least is 0 (at x = 0), the greatest 27 (at x = −3).

The answer is (least, greatest). The kku30593_math solver with a = 3."""

from otk.sheets.kku30593_math.q09 import check, solve  # noqa: F401

PARAMS = {'a': 3, 'lo': -3, 'hi': 2}
ANSWER = (0, 27)
VARIANTS = [{'lo': 1}, {'hi': 5}, {'a': 2, 'lo': -4, 'hi': 2}]
