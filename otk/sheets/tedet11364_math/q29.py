"""ข้อ 29 — 11 + 16 + 17 + 20.

``check`` counts the touching pairs of cubes; n is the 12 cubes."""
PARAMS = {'n': 12}
ANSWER = 64
VARIANTS = [{'n': 8}]


def solve(n=12):
    total = 0
    for a in range(1, n + 1):
        for b in range(a, n + 1):
            for c in range(b, n + 1):
                if a * b * c == n:
                    total += 3 * n - a * b - b * c - c * a
    return total


def check(n=12):
    boxes = {tuple(sorted((a, b, n // (a * b)))) for a in range(1, n + 1) for b in range(1, n + 1) if n % (a * b) == 0}
    total = 0
    for a, b, c in boxes:
        cubes = {(x, y, z) for x in range(a) for y in range(b) for z in range(c)}
        total += sum(((x + 1, y, z) in cubes) + ((x, y + 1, z) in cubes) + ((x, y, z + 1) in cubes) for x, y, z in cubes)
    return total

