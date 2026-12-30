"""ข้อ 160 — 5050 − 1683 = 3367 for the numbers not divisible by 3, plus 21 + 42 + 63 + 84 = 210: 3577.

``check`` tests each number; N is the last number."""
PARAMS = {'N': 100}
ANSWER = 3577
VARIANTS = [{'N': 60}]


def solve(N=100):
    def multiples(d):
        k = N // d
        return d * k * (k + 1) // 2
    return multiples(1) - multiples(3) + multiples(21)


def check(N=100):
    return sum(n for n in range(1, N + 1) if n % 7 == 0 or n % 3)
