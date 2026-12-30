"""ข้อ 27 — (2x − 1)² − (2y − 3)² = 24 gives (4, 4), (3, 2) and (3, 1).

``check`` searches the pairs; c is the 8."""
PARAMS = {'c': 8}
ANSWER = 3
VARIANTS = [{'c': 10}]


def solve(c=8):
    n = 4 * c - 8
    out = set()
    for d in range(1, n + 1):
        if n % d == 0 and d < n // d and (d + n // d) % 2 == 0:
            u, v = (d + n // d) // 2, (n // d - d) // 2
            for s in (v, -v):
                if u % 2 and s % 2 and s + 3 >= 2:
                    out.add(((u + 1) // 2, (s + 3) // 2))
    return len(out)


def check(c=8):
    return sum(x * x - y * y - x + 3 * y == c for x in range(1, 200) for y in range(1, 200))

