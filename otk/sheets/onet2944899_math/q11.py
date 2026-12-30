"""ข้อ 11 — Only solid 2 has the heights 1, 2 at the back, 3, 1 in the middle and 1 in front. The answer is the option number.

``check`` builds the solids from cubes and counts them from above; plan lists the rows from back to front."""
PARAMS = {'plan': ((0, 1, 2), (3, 1, 0), (1, 0, 0))}
ANSWER = 2
VARIANTS = [{'plan': ((0, 0, 2), (3, 1, 1), (1, 0, 0))}]


def solve(plan=((0, 1, 2), (3, 1, 0), (1, 0, 0))):
    solids = (((0, 0, 0), (3, 1, 2), (1, 1, 0)), ((0, 1, 2), (3, 1, 0), (1, 0, 0)), ((0, 0, 2), (3, 1, 1), (1, 0, 0)), ((1, 1, 2), (3, 0, 0), (1, 0, 0)))
    return solids.index(tuple(map(tuple, plan))) + 1


def check(plan=((0, 1, 2), (3, 1, 0), (1, 0, 0))):
    drawn = {1: '000312110', 2: '012310100', 3: '002311100', 4: '112300100'}
    for k, text in drawn.items():
        cubes = [(i // 3, i % 3, z) for i, h in enumerate(text) for z in range(int(h))]
        if all(sum(c[:2] == (r, x) for c in cubes) == plan[r][x] for r in range(3) for x in range(3)):
            return k

