"""ข้อ 24 — Q₁ = 54.5 lies in 50–59: 49.5 + 10(N/4 − 7)/8 = 54.5 gives N/4 = 11 and N = 44.

Table, as printed: 30–39, …, 90–99 with frequencies 2, 5, 8, 7, a, b, c. ``check`` tries N and reads Q₁ off the
cumulative frequency graph, splitting the remainder among the last classes (which cannot move Q₁)."""
from fractions import Fraction

PARAMS = {'q1': Fraction(109, 2), 'freqs': (2, 5, 8, 7)}
ANSWER = 44
VARIANTS = [{'q1': 52}, {'q1': 57}, {'freqs': (3, 4, 10, 6), 'q1': Fraction(107, 2)}]


def solve(q1, freqs):
    return 4 * (freqs[0] + freqs[1] + (q1 - Fraction(99, 2)) * freqs[2] / 10)


def check(q1, freqs):
    found = []
    for N in range(sum(freqs) + 3, 120):
        table = [*freqs, 1, 1, N - sum(freqs) - 2]

        def below(x):
            return sum(f * min(1, max(0, (x - (29.5 + 10 * i)) / 10)) for i, f in enumerate(table))
        if abs(below(float(q1)) - N / 4) < 1e-9:
            found.append(N)
    return found[0] if len(found) == 1 else None
