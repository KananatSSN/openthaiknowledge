"""ข้อ 30 — at most 4 hours is everyone but the 19.2% over 4: 80.8% of 400 = 323.2, about 323 (option 4).

The answer is the nearest option. ``check`` adds the other three bars.
"""

PARAMS = {"n": 400, "bars": (19.2, 39.7, 30.5, 10.6), "options": (23, 132, 232, 323)}
ANSWER = 323
VARIANTS = [{"n": 100}, {"n": 300}, {"bars": (40.0, 30.0, 20.0, 10.0)}]


def solve(n=400, bars=(19.2, 39.7, 30.5, 10.6), options=(23, 132, 232, 323)):
    v = n * (100 - bars[0]) / 100
    return min(options, key=lambda o: abs(o - v))


def check(n=400, bars=(19.2, 39.7, 30.5, 10.6), options=(23, 132, 232, 323)):
    v = n * sum(bars[1:]) / 100
    return min(options, key=lambda o: abs(o - v))
