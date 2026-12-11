"""ข้อ 22 — each pair (a₂ₖ₋₁ + a₂ₖ) is 6 more than the one before: 20 pairs add to 20 · 10 + 6 · 190 = 1340.

The answer is a₁ + … + a_N (N even). ``check`` builds a concrete sequence (a₁ = 4, say) and adds it."""

PARAMS = {'s12': 10, 'step': 3, 'N': 40}
ANSWER = 1340
VARIANTS = [{'N': 10}, {'s12': -4, 'step': 5}, {'s12': 7, 'step': -1, 'N': 22}]


def solve(s12=10, step=3, N=40):
    m = N // 2
    return m * s12 + 2 * step * m * (m - 1) // 2


def check(s12=10, step=3, N=40):
    a = [4, s12 - 4]
    while len(a) < N:
        a.append(a[-2] + step)
    return sum(a[:N])
