"""ข้อ 16 — vertices A(3, −4) and B(3, 2); the parabolas meet at x = 3 ± √3, so ABC has base 6 and height √3: area 3√3.

The answer is the area. The kku23631_math solver with this paper's parabolas."""

from otk.sheets.kku23631_math.q18 import check, solve  # noqa: F401

PARAMS = {'p': (1, -6, 5), 'q': (-1, 6, -7)}
ANSWER = 3 * 3 ** 0.5
VARIANTS = [{'p': (1, -6, 3)}, {'q': (-1, 6, -11)}, {'p': (1, -4, 0), 'q': (-1, 4, -6)}]
TOL = 1e-6
