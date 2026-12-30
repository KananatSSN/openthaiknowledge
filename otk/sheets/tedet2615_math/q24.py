"""ข้อ 24 — The fingers repeat after 8, and 60 leaves 4. The answer is the option number.

``check`` counts finger by finger; n is the 60."""
PARAMS = {'n': 60}
ANSWER = 4
VARIANTS = [{'n': 57}]


def solve(n=60):
    return (1, 2, 3, 4, 5, 4, 3, 2)[(n - 1) % 8]


def check(n=60):
    at, step = 1, 1
    for _ in range(n - 1):
        if at + step not in range(1, 6):
            step = -step
        at += step
    return at

