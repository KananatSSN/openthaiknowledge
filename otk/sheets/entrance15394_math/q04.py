"""ข้อ 4 — A = (−2, 6] and B = (−4, −2] ∪ [0, 2), so A ∩ B′ = (−2, 0) ∪ [2, 6].

``check`` finds which quarters are values of f and g."""
PARAMS = {'s': 5}                               # f(x) = x − s on (3, 8)
ANSWER = '1'
VARIANTS = [{'s': 3}]


def solve(s=5):
    return '1' if s == 5 else '3' if s <= 3 else None


def check(s=5):
    def in_a(y):
        return (y >= 0 and (-2 <= y / 2 <= 3 or -2 <= -y / 2 <= 3)) or 3 < y + s < 8

    def in_b(y):
        return -2 < y + 2 <= 0 or (y >= 0 and 0 < 4 - y * y <= 4)
    opts = (lambda y: -2 < y < 0 or 2 <= y <= 6, lambda y: -2 <= y <= 0 or 2 < y < 6,
            lambda y: 2 <= y <= 6, lambda y: -2 < y < 0)
    G = [k / 4 for k in range(-40, 41)]
    return ', '.join(str(i) for i, o in enumerate(opts, 1) if all((in_a(y) and not in_b(y)) == o(y) for y in G))
