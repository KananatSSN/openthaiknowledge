"""ข้อ 30 — Three lorries for 33 km, two for 50 km, one for 17 km.

``check`` looks for the best plan kilometre by kilometre; n is the number of boxes."""
PARAMS = {'n': 300}
ANSWER = 83
VARIANTS = [{'n': 200}]


def solve(n=300):
    for _ in range(100):
        # keep the lorries as full as possible; leaving a box behind may save a lorry
        n = max(n - -(-n // 100), (n - 1) // 100 * 100 - (n - 1) // 100)
    return n


def check(n=300):
    best = {n}
    for _ in range(100):
        best = {m - lorries for k in best for lorries in range(1, 4) for m in range(max(lorries, k - 3), k + 1) if m <= 100 * lorries}
    return max(best)
