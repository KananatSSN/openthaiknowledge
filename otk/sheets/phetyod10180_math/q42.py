"""ข้อ 42 — Modulo 49, 99 ≡ 1 and 97 ≡ −1, so a ≡ 1; modulo 8, 3 + a ≡ 0, so a ≡ 5: a = 197.

``check`` tries a = 1, 2, … for many n."""
PARAMS = {'m': 392}
ANSWER = 197
VARIANTS = [{'m': 196}]


def solve(m=392):
    two = m // 49
    return next(a for a in range(1, m + 1, 49) if (3 + a) % two == 0)


def check(m=392):
    return next(a for a in range(1, m + 1)
                if all((99 ** (2 * n + 1) + a * 97 ** (2 * n + 1)) % m == 0 for n in range(1, 15)))
