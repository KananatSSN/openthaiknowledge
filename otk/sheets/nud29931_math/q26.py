"""ข้อ 26 — 600 m drawn as 12 cm: 60,000 cm / 12 cm, a scale of 1 : 5,000 (option 2).

The answer is the scale's second number. ``check`` searches the options for one that maps 600 m to 12 cm.
"""

PARAMS = {"metres": 600, "cm": 12}
ANSWER = 5000
VARIANTS = [{"cm": 6}, {"metres": 2400}, {"metres": 200, "cm": 10}]


def solve(metres=600, cm=12):
    return metres * 100 // cm


def check(metres=600, cm=12):
    return next(k for k in range(1, 10 ** 7) if cm * k == metres * 100)
