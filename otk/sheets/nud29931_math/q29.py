"""ข้อ 29 — of 400 people, 30.5% use 1-2 hours and 19.2% more than 4: (30.5 − 19.2)% of 400 = 45.2, about 45 (option 1).

The answer is the nearest option. ``check`` counts each group and rounds.
"""

PARAMS = {"n": 400, "a": 30.5, "b": 19.2, "options": (45, 55, 65, 75)}
ANSWER = 45
VARIANTS = [{"a": 39.7}, {"n": 600}, {"b": 10.6}]


def solve(n=400, a=30.5, b=19.2, options=(45, 55, 65, 75)):
    d = n * (a - b) / 100
    return min(options, key=lambda o: abs(o - d))


def check(n=400, a=30.5, b=19.2, options=(45, 55, 65, 75)):
    d = round(n * a) / 100 - round(n * b) / 100
    return min(options, key=lambda o: abs(o - d))
