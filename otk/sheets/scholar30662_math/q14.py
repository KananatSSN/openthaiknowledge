"""ข้อ 14 — Q₁ + Q₃ = 140 and Q₃ − Q₁ = 6 give 67 and 73, so d = 71 = c and a + b = 134: outlier 50, mean 897/13 = 69, P₆₅ = 71.

Positions are r(n + 1)/100. ``check`` searches for a, b, c, d; low is the least value."""
PARAMS = {'low': 50}
ANSWER = '(1) 50; (2) 69; (3) 71'
VARIANTS = [{'low': 37}]


def solve(low=50):
    q1, q3 = 70 - 3, 70 + 3
    d = 2 * q3 - 75
    # 71 ≤ c ≤ d = 71
    assert d == 71 and low < q1 - 9 < 59 and 81 < q3 + 9
    total = low + 59 + 2 * q1 + 68 + 70 + 70 + 71 + d + d + 75 + 77 + 81
    return f'(1) {low}; (2) {total / 13:g}; (3) {d}'


def check(low=50):
    def at(data, r):
        k = r * (len(data) + 1)
        i, part = k // 100, k % 100 / 100
        return data[i - 1] + part * (data[i] - data[i - 1])
    found = set()
    for a in range(59, 69):
        for b in range(a, 69):
            for c in range(71, 76):
                for d in range(c, 76):
                    data = [low, 59, a, b, 68, 70, 70, 71, c, d, 75, 77, 81]
                    q1, q3 = at(data, 25), at(data, 75)
                    if q3 - q1 == 6 and q1 + q3 == 2 * at(data, 50):
                        out = [x for x in data if x < q1 - 9 or x > q3 + 9]
                        found.add(f'(1) {", ".join(map(str, out))}; (2) {sum(data) / 13:g}; (3) {at(data, 65):g}')
    assert len(found) == 1
    return found.pop()
