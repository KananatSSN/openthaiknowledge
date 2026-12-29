"""ข้อ 17 — S₅ = 90 gives a₃ = 18 and S₁₀ = 5 gives a₁ + a₁₀ = 1, so d = −7, a₁ = 32 and a₁₁ = −38.

``check`` tries whole first terms and differences."""
PARAMS = {'s5': 90, 's10': 5, 'n': 11}
ANSWER = -38
VARIANTS = [{'s10': 55}, {'n': 8}]


def solve(s5=90, s10=5, n=11):
    d = (s10 - 2 * s5) / 25      # S₁₀ − 2S₅ = 25d
    a = s5 / 5 - 2 * d
    return a + (n - 1) * d


def check(s5=90, s10=5, n=11):
    for a in range(-200, 201):
        for d in range(-50, 51):
            terms = [a + k * d for k in range(max(n, 10))]
            if sum(terms[:5]) == s5 and sum(terms[:10]) == s10:
                return terms[n - 1]
    raise ValueError('no whole sequence')
