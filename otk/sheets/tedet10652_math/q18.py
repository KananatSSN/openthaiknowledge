"""ข้อ 18 — 103 m a minute.

``check`` walks minute by minute; t is the time."""
PARAMS = {'t': 3}
ANSWER = 309
VARIANTS = [{'t': 4}]


def solve(t=3):
    return (48 + 55) * t


def check(t=3):
    john = thomas = 0
    for _ in range(t):
        john += 48
        thomas += 55
    return john + thomas

