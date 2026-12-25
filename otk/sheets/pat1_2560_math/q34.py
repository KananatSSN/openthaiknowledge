"""ข้อ 34 — Q₁ = 80.5 and Q₃ = 80.5 + 15 = 95.5 are class boundaries, so the last class holds N/4 = 8 and N = 32;
above 80 there are 3N/4 = 24 students.

Table, as printed: 66–70, …, 96–100 with 2, 3, a, 5, 7, b, 8 students. ``check`` tries every a and b and reads the
quartiles by interpolation."""
from fractions import Fraction

PARAMS = {'known': (2, 3, 5, 7, 8)}
ANSWER = 24
VARIANTS = [{'known': (2, 3, 5, 7, 9)}, {'known': (1, 4, 6, 7, 10)}, {'known': (3, 3, 2, 6, 7)}]


def solve(known):
    f1, f2, _, _, last = known
    return 3 * last if last > f1 + f2 else None


def check(known):
    found = []
    for a in range(1, 40):
        for b in range(1, 40):
            f = [known[0], known[1], a, known[2], known[3], b, known[4]]
            N = sum(f)

            def quantile(share):
                need, low = share * N, Fraction(131, 2)
                for c in f:
                    if need <= c:
                        return low + 5 * need / c
                    need, low = need - c, low + 5
            q1, q3 = quantile(Fraction(1, 4)), quantile(Fraction(3, 4))
            if q1 == Fraction(161, 2) and (q3 - q1) / 2 == Fraction(15, 2):
                found.append(sum(f[3:]))
    return found[0] if len(found) == 1 else None
