"""ข้อ 23 — The sum of the equations is 2(x + y + z) = 9.8, so {y} + [z] = 4.9 − 4.2 = 0.7 and {y} = 0.7 (x = 1.9, y = 2.7, z = 0.3).

``check`` tries all numbers in tenths; right holds the right sides in tenths."""
PARAMS = {'right': (42, 36, 20)}
ANSWER = 0.7
TOL = 1e-9
VARIANTS = [{'right': (42, 34, 18)}]


def solve(right=(42, 36, 20)):
    return ((sum(right) - 2 * right[0]) / 2 % 10) / 10


def check(right=(42, 36, 20)):
    found = set()
    for x in range(1, 100):
        for y in range(1, 100):
            z2 = 2 * right[2] - 2 * (x // 10 * 10) - 2 * (y % 10)       # twice z, from the third equation
            z = z2 // 2
            if z > 0 and x + y // 10 * 10 + z % 10 == right[0] and y + z // 10 * 10 + x % 10 == right[1]:
                found.add(y % 10)
    return found.pop() / 10 if len(found) == 1 else None

