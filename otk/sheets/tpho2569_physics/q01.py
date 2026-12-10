"""Theory 1 a: work from Q_H via the entropy balance (temperatures in Celsius, T(K)=T(C)+273)."""

from ._engine import bisect


def solve(heat_in=1000.0, hot_c=327.0, cold_c=27.0):
    return heat_in * (1 - (cold_c + 273) / (hot_c + 273))


def check(heat_in=1000.0, hot_c=327.0, cold_c=27.0):
    hot, cold = hot_c + 273, cold_c + 273
    # Total entropy change of the working substance is zero over the cycle.
    heat_out = bisect(lambda q: heat_in / hot - q / cold, 0, heat_in)
    return heat_in - heat_out


PARAMS = {"heat_in": 1000.0, "hot_c": 327.0, "cold_c": 27.0}
VARIANTS = [
    {"heat_in": 500.0, "hot_c": 227.0, "cold_c": 27.0},
    {"heat_in": 2400.0, "hot_c": 527.0, "cold_c": 127.0},
    {"heat_in": 800.0, "hot_c": 127.0, "cold_c": -73.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
