"""ข้อ 21 — with T the joint time, A alone takes 2(T − 1) and B 2(T + 2); 1/(2(T − 1)) + 1/(2(T + 2)) = 1/T gives T = 4.

The answer is T. ``check`` tries times in tenths."""

from fractions import Fraction

PARAMS = {'early': 1, 'late': 2}
ANSWER = 4
VARIANTS = [{'late': 3}, {'early': 2, 'late': 4}, {'early': 3, 'late': 5}]


def solve(early=1, late=2):
    # T(T + late) + T(T - early) = 2(T - early)(T + late)  ->  T(late - early) ... linear in T
    v = Fraction(2 * early * late, late - early)
    return int(v) if v.denominator == 1 else float(v)


def check(early=1, late=2):
    for k in range(1, 100000):
        T = k / 100
        if T > early and abs(1 / (2 * (T - early)) + 1 / (2 * (T + late)) - 1 / T) < 1e-12:
            return int(T) if T == int(T) else T
    return None
