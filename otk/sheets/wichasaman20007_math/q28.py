"""ข้อ 28 — each block 5j + 1 … 5j + 4 adds to 20j + 10, so k blocks add to 10k². 10k² = 9000 gives k = 30 blocks:
n = 4·30 = 120.

Numbers not divisible by m, target S. ``check`` adds the sequence term by term."""

PARAMS = {'m': 5, 'S': 9000}
ANSWER = 120
VARIANTS = [{'m': 3, 'S': 300}, {'S': 1051}, {'m': 7, 'S': 336}]


def solve(m=5, S=9000):
    block = lambda k: m * (m - 1) * k * k // 2            # sum of k full blocks
    k = 0
    while block(k + 1) <= S:
        k += 1
    total, n = block(k), k * (m - 1)
    x = k * m
    while total < S:
        x += 1
        if x % m:
            total += x
            n += 1
    return n if total == S else None


def check(m=5, S=9000):
    total = n = 0
    x = 0
    while total < S:
        x += 1
        if x % m:
            total += x
            n += 1
    return n if total == S else None
