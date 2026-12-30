"""ข้อ 24 — The differences are 37, 39, 50, 37, 45 and 52. The answer is the option number.

``check`` tries the number for 2560; o lists the years."""
PARAMS = {'o': [2558, 2559, 2560, 2561, 2562]}
ANSWER = 2
VARIANTS = [{'o': [2559, 2560, 2561, 2562, 2558]}]


def solve(o=[2558, 2559, 2560, 2561, 2562]):
    x = (298 - 42 - 46 - 60 - 10 - 14) // 3
    quakes = [42, 46, 60, x, x + 10, x + 14]
    gap = {2557 + k: a - b for k, (a, b) in enumerate(zip(quakes, (5, 7, 10, 5, 7, 4)))}
    return o.index(sorted(gap, key=gap.get)[-2]) + 1


def check(o=[2558, 2559, 2560, 2561, 2562]):
    x = next(x for x in range(100) if 42 + 46 + 60 + x + (x + 10) + (x + 10 + 4) == 298)
    gap = dict(zip(range(2557, 2563), (42 - 5, 46 - 7, 60 - 10, x - 5, x + 10 - 7, x + 14 - 4)))
    return next(k for k, y in enumerate(o, 1) if sum(g > gap[y] for g in gap.values()) == 1)

