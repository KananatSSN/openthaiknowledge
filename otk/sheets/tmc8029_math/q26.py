"""ข้อ 26 — 14, 65, 341, 92, 737, 713, 371, 371, …: from the seventh term on it is 371.

``check`` runs through the terms; a is the first term."""
PARAMS = {'a': 14}
ANSWER = 371
VARIANTS = [{'a': 3}]


def solve(a=14):
    seen = []
    while a not in seen:
        seen.append(a)
        a = sum(int(c) ** 3 for c in str(a))
    start = seen.index(a)
    return seen[start + (2024 - start) % (len(seen) - start)]


def check(a=14):
    for _ in range(2024):
        n, a = a, 0
        while n:
            n, d = divmod(n, 10)
            a += d * d * d
    return a

