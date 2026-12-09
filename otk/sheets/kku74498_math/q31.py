"""ข้อ 31 — 1 watermelon, 2 apples and 3 oranges to 6 people, one each: 6!/(1!·2!·3!) = 60.

The answer is the count. The kku30593_math solver with these fruit."""

from otk.sheets.kku30593_math.q23 import check, solve  # noqa: F401

PARAMS = {'fruit': (1, 2, 3)}
ANSWER = 60
VARIANTS = [{'fruit': (1, 1, 3)}, {'fruit': (2, 2, 2)}, {'fruit': (3, 2, 0)}]
