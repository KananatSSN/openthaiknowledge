"""ข้อ 15 — x = −3, −1 or 1 (each of the three numbers may be the sum): 9 + 1 + 1 = 11.

``check`` tries all x from −50 to 50; s is the step between the numbers."""
PARAMS = {'s': 1}
ANSWER = 11
VARIANTS = [{'s': 2}]


def solve(s=1):
    # x = 2x + 3s, x + s = 2x + 2s, x + 2s = 2x + s
    return sum(v * v for v in {-3 * s, -s, s})


def check(s=1):
    total = 0
    for x in range(-50, 51):
        t = (x, x + s, x + 2 * s)
        total += x * x * any(2 * v == sum(t) for v in t)
    return total

