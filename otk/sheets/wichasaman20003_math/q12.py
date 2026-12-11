"""ข้อ 12 — 1210 = 121 · 10 and 11¹¹¹ = 121 · 11¹⁰⁹ with 11¹⁰⁹ ≡ 1 (mod 10), so 11¹¹¹ ≡ 121 (mod 1210).

The answer is bᵉ mod m. ``solve`` uses the factorisation m = b² · t; ``check`` uses ``pow``."""

PARAMS = {'b': 11, 'e': 111, 'm': 1210}
ANSWER = 121
VARIANTS = [{'e': 50}, {'b': 7, 'e': 40, 'm': 490}, {'b': 13, 'e': 9, 'm': 169 * 3}]


def solve(b=11, e=111, m=1210):
    t = m // (b * b)
    assert t * b * b == m and e >= 2
    return b * b * pow(b, e - 2, t) % m


def check(b=11, e=111, m=1210):
    return pow(b, e, m)
