"""ข้อ 18 — 10 and 9 cubes.

``check`` counts layer by layer; a and b are the plans with the heights."""
PARAMS = {'a': ((3, 1, 1), (1, 1, 2), (0, 0, 1)), 'b': ((0, 2, 1), (1, 1, 1), (1, 0, 2))}
ANSWER = 90
VARIANTS = [{'a': ((3, 1, 1), (1, 1, 2), (0, 0, 2)), 'b': ((0, 2, 1), (1, 1, 1), (1, 0, 2))}]


def solve(a=((3, 1, 1), (1, 1, 2), (0, 0, 1)), b=((0, 2, 1), (1, 1, 1), (1, 0, 2))):
    return sum(map(sum, a)) * sum(map(sum, b))


def check(a=((3, 1, 1), (1, 1, 2), (0, 0, 1)), b=((0, 2, 1), (1, 1, 1), (1, 0, 2))):
    def cubes(plan):
        return len({(r, c, z) for z in range(5) for r, row in enumerate(plan) for c, h in enumerate(row) if z < h})
    return cubes(a) * cubes(b)

