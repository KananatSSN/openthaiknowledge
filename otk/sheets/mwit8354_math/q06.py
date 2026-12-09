"""ข้อ 7 — as 8519 item 7: 5 km a day, 3 days on and 1 off, 105 km in 4 weeks."""

from otk.sheets.mwit8519_math.q07 import check, solve  # noqa: F401

PARAMS = {"km": 5, "on": 3, "off": 1, "days": 28}
ANSWER = 105
VARIANTS = [{"days": 30}, {"on": 5, "off": 2}, {"km": 3, "days": 10}]
