"""ข้อ 30 — m³ + 6m² + 5m ≡ m(m + 1)(m + 2) ≡ 0 (mod 3) but the right side is 1 more than a multiple of 3: no pairs.

``check`` searches; r is the constant term. For large |n| the root m lies strictly between 3n − 2 and 3n − 1, so the
window is enough."""
PARAMS = {'r': 1}
ANSWER = 0
VARIANTS = [{'r': 0}]


def solve(r=1):
    if r % 3:
        return 0
    # 27n³ + 9n² + 9n + r is a multiple of 9 plus r; go through n and bisect for m ≥ −1, list the rest
    count = 0
    for n in range(-300, 301):
        right = 27 * n ** 3 + 9 * n ** 2 + 9 * n + r
        count += sum(m * (m + 1) * (m + 5) == right for m in {*range(-8, 9), *range(3 * n - 8, 3 * n + 9)})
    return count


def check(r=1):
    left = {}
    for m in range(-1000, 1001):
        left.setdefault(m ** 3 + 6 * m ** 2 + 5 * m, []).append(m)
    return sum(len(left.get(27 * n ** 3 + 9 * n ** 2 + 9 * n + r, ())) for n in range(-300, 301))
