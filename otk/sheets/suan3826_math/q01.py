"""ข้อ 1 — strictly between 2 and 1,149 (3 to 1,148): evens sum to 329,868 and odd multiples of 7 to 47,248, so 377,116 (the
inclusive count gives the trap 377,118).

The answer is the sum. ``solve`` uses inclusion–exclusion; ``check`` adds number by number."""

PARAMS = {'lo': 2, 'hi': 1149, 'p': 2, 'q': 7}
ANSWER = 377116
VARIANTS = [{'hi': 1000}, {'q': 5}, {'lo': 10, 'hi': 100, 'p': 3}]


def solve(lo=2, hi=1149, p=2, q=7):
    a, b = lo + 1, hi - 1
    S = lambda k: k * (b // k + (a - 1) // k + 1) * (b // k - (a - 1) // k) // 2
    return S(p) + S(q) - S(p * q)


def check(lo=2, hi=1149, p=2, q=7):
    return sum(n for n in range(lo + 1, hi) if n % p == 0 or n % q == 0)
