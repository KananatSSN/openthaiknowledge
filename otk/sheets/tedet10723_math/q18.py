"""ข้อ 18 — In the layer with k² cubes (k − 2)² stay hidden, but not in the lowest one: 1 + 4 + 9 + 16.

``check`` builds the solid and looks at the neighbours; n is the 140 cubes."""
PARAMS = {'n': 140}
ANSWER = 30
VARIANTS = [{'n': 91}]


def solve(n=140):
    k = 0
    while n:
        k += 1
        n -= k * k
    return sum(j * j for j in range(1, k - 2))


def check(n=140):
    cubes, k = set(), 0
    while len(cubes) < n:
        k += 1
        cubes |= {(x, y, -k) for x in range(k) for y in range(k)}
    step = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    return sum(all((x + a, y + b, z + c) in cubes for a, b, c in step) for x, y, z in cubes)

