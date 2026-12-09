"""ข้อ 1.8 — the subgroups of Z₅₀₀ (the stem says "generator" in parentheses, but asks for กรุปย่อย): one per divisor, τ(2²5³) = 12.

The answer is the count. ``check`` collects the distinct ⟨k⟩.
"""

PARAMS = {"n": 500}
ANSWER = 12
VARIANTS = [{"n": 12}, {"n": 97}, {"n": 360}]
NOTE = "The stem prints 'กรุปย่อย (generator)'; read as the number of subgroups, as the transcriber did."


def solve(n=500):
    out, m, p = 1, n, 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m, e = m // p, e + 1
        out *= e + 1
        p += 1
    return out * (2 if m > 1 else 1)


def check(n=500):
    return len({frozenset(k * j % n for j in range(n)) for k in range(n)})
