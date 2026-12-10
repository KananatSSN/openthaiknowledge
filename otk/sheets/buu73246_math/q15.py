"""ข้อ 15 — (2x²y − 2xy² + y)dx + (x − 2y)dy = 0 แม่นตรงหรือไม่: M_y = 2x² − 4xy + 1, N_x = 1, ไม่เป็น.

The answer is False. ``solve`` compares the partials at a point by formula; ``check`` by finite differences (``_eq15``).
"""

from ._eq15 import exact, mn

PARAMS = {"k": 1.0}
ANSWER = False
VARIANTS = [{"k": 2.0}, {"k": 0.0}, {"k": -1.0}]


def solve(k=1.0):
    x, y = 0.7, 0.3
    return abs((2 * x * x - 4 * x * y + k) - 1.0) < 1e-12


def check(k=1.0):
    return exact(*mn(k))
