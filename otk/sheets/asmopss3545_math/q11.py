"""ข้อ 11 — Two valves empty 2/3 of the tank in 2/3 of 3 hours; one valve empties the last 1/3 in 2 hours.

``check`` lets the water out minute by minute."""
PARAMS = {'part': 3}                            # 1/part of the tank is left to one valve
ANSWER = 240
VARIANTS = [{'part': 2}]


def solve(part=3):
    return 180 * (part - 1) / part + 360 / part


def check(part=3):
    water, t = 360, 0
    while water:
        water, t = water - (2 if water > 360 // part else 1), t + 1
    return t
