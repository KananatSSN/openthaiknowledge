"""ข้อ 21 — All rods get six cubes; three move from each tall one.

``check`` moves cube by cube; h lists the heights."""
PARAMS = {'h': (9, 4, 2, 6, 9)}
ANSWER = 6
VARIANTS = [{'h': (9, 5, 2, 4, 10)}]


def solve(h=(9, 4, 2, 6, 9)):
    mean = sum(h) // 5
    return sum(max(v - mean, 0) for v in h)


def check(h=(9, 4, 2, 6, 9)):
    rods, n = sorted(h), 0
    while rods[0] != rods[-1]:
        rods[0] += 1
        rods[-1] -= 1
        rods.sort()
        n += 1
    return n

