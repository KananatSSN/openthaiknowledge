"""ข้อ 13 — 10³ > 2025 − …, so deg P ≤ 2; then 11a₂ + a₁ = 210 and a₀ = 10a₂ − 75 ≥ 0, so P(−1) = 22a₂ − 285 with 8 ≤ a₂ ≤ 19: the
largest |P(−1)| is 133.

The answer is max |P(−1)| for P(1) = S, P(10) = V. ``check`` searches coefficient lists."""

PARAMS = {'S': 135, 'V': 2025}
ANSWER = 133
VARIANTS = [{'S': 108, 'V': 1998}, {'S': 72, 'V': 1953}, {'S': 117, 'V': 1890}]
NOTE = 'Variants keep V − S a multiple of 9 so a degree-2 polynomial exists.'


def solve(S=135, V=2025):
    best = None
    # degree 2: a2*100 + a1*10 + a0 = V, a2 + a1 + a0 = S  ->  99 a2 + 9 a1 = V - S
    if (V - S) % 9 == 0:
        m = (V - S) // 9                  # 11 a2 + a1 = m
        for a2 in range(2, m // 11 + 1):
            a1 = m - 11 * a2
            a0 = S - a2 - a1
            if a1 >= 1 and a0 >= 0:
                val = abs(a0 - a1 + a2)
                best = val if best is None else max(best, val)
    return best


def check(S=135, V=2025):
    best = None
    for n in range(0, 4):
        def rec(k, coeffs, s, v):
            nonlocal best
            if k < 0:
                if s == S and v == V:
                    val = abs(sum(cf * (-1) ** i for i, cf in enumerate(reversed(coeffs))))
                    best = val if best is None else max(best, val)
                return
            for cf in range(k, S - s + 1):
                if v + cf * 10 ** k > V:
                    break
                rec(k - 1, coeffs + [cf], s + cf, v + cf * 10 ** k)
        rec(n, [], 0, 0)
    return best
