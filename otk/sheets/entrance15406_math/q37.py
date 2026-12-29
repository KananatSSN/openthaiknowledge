"""ข้อ 37 — Each term is 2/(4n²), so the sum is s/2.

``check`` compares partial sums."""
PARAMS = {'top': 2}
ANSWER = '3'
VARIANTS = [{'top': 4}, {'top': 1}]


def solve(top=2):
    return {4: '1', 3: '2', 2: '3', 1: '4'}[top]


def check(top=2):
    n = 200000
    s = sum(1 / k ** 2 for k in range(1, n))
    v = sum(top / (2 * k) ** 2 for k in range(1, n))
    return ', '.join(str(i) for i, r in enumerate((1, 0.75, 0.5, 0.25), 1) if abs(v - r * s) < 1e-9) or '5'
