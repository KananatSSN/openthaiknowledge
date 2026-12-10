"""ข้อ 4 — 11¹⁰⁰⁰ ≡ 1, so 11⁹⁹⁸ ≡ 11⁻² ≡ 121⁻¹ ≡ 6281 (mod 10000): 11·6 + 12·2 + 13·8 + 28·1 = 222.

The answer is the weighted digit sum. ``solve`` inverts 11^(1000 − e); ``check`` raises 11 to e directly."""

PARAMS = {'e': 998, 'w': (11, 12, 13, 28)}
ANSWER = 222
VARIANTS = [{'e': 997}, {'e': 999}, {'w': (1, 2, 3, 4)}]


def solve(e=998, w=(11, 12, 13, 28)):
    m = 10000
    assert pow(11, 1000, m) == 1
    r = pow(pow(11, 1000 - e, m), -1, m)
    digits = [r // 1000, r // 100 % 10, r // 10 % 10, r % 10]
    return sum(x * y for x, y in zip(w, digits))


def check(e=998, w=(11, 12, 13, 28)):
    r = 1
    for _ in range(e):
        r = r * 11 % 10000
    s = f"{r:04d}"
    return sum(x * int(c) for x, c in zip(w, s))
