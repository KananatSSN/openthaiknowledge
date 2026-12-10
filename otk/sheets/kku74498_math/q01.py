"""ข้อ 1 — a ball of radius 6 has volume 4/3·π·216 = 288π.

The answer is the coefficient of π. The kku30593_math solver with radius 6."""

from otk.sheets.kku30593_math.q13 import check, solve  # noqa: F401

PARAMS = {'r': 6}
ANSWER = 288
VARIANTS = [{'r': 3}, {'r': 9}, {'r': 12}]
