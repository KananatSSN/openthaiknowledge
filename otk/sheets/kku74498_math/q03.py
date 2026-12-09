"""ข้อ 3 — rectangle with AB = 4 and AC = 3: the diagonal AD = √(4² + 3²) = 5.

The answer is AD. The kku30593_math solver (the diagonal of a rectangle) with these sides."""

from otk.sheets.kku30593_math.q15 import check, solve  # noqa: F401

PARAMS = {'ab': 4, 'bc': 3}
ANSWER = 5.0
VARIANTS = [{'ab': 12, 'bc': 5}, {'ab': 15, 'bc': 8}, {'ab': 40, 'bc': 9}]
TOL = 1e-9
