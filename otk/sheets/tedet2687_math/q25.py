"""ข้อ 25 — The differences between the three numbers never change: 20 − 1.

``check`` runs the machine 2,016 times; a is the 20."""
PARAMS = {'a': 20}
ANSWER = 19
VARIANTS = [{'a': 27}]


def solve(a=20):
    return max(a, 1, 3) - min(a, 1, 3)


def check(a=20):
    x, y, z = a, 1, 3
    for _ in range(2016):
        x, y, z = x + y, y + z, z + x
    return max(x, y, z) - min(x, y, z)

