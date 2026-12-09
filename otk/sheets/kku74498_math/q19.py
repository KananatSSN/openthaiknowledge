"""ข้อ 19 — y = 0.03x + 15 (3 degrees per 100 m) reaches 90 at x = 75/0.03 = 2500 m.

The answer is the depth. The kku30593_math solver with 3 per 100 m from 15."""

from otk.sheets.kku30593_math.q07 import check, solve  # noqa: F401

PARAMS = {'rise': 3, 'per': 100, 'top': 15, 'temp': 90}
ANSWER = 2500
VARIANTS = [{'temp': 60}, {'per': 50}, {'temp': 99, 'rise': 4, 'top': 19}]
