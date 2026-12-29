"""ข้อ 17 — The sums are squares: ((p + 1)/2)² + ((q + 1)/2)² = 13², so 5 and 12: p + q = 9 + 23 = 32.

``check`` adds the odd numbers for every pair."""
PARAMS = {'top': 25}
ANSWER = 32
VARIANTS = [{'top': 33}]


def solve(top=25):
    n = (top + 1) // 2
    a, b = next((a, b) for a in range(1, n) for b in range(a, n) if a * a + b * b == n * n)
    return 2 * (a + b) - 2


def check(top=25):
    def odd(p):
        return sum(range(1, p + 1, 2))
    hits = {p + q for p in range(1, top + 1, 2) for q in range(1, top + 1, 2) if odd(p) + odd(q) == odd(top)}
    assert len(hits) == 1
    return hits.pop()
