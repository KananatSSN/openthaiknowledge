"""ข้อ 14 — 400 girls and so 200 boys in ม.3, half of them with A or O.

``check`` tries the number of girls; w is the 65 percent."""
from fractions import Fraction

PARAMS = {'w': 65}
ANSWER = 100
VARIANTS = [{'w': 78}]


def solve(w=65):
    boys = 600 - Fraction(1600 * w, 100) * Fraction(5, 13)
    return boys * (35 + 15) / 100


def check(w=65):
    give = {'A': 'A AB', 'B': 'B AB', 'O': 'A B AB O', 'AB': 'AB'}
    share = {'A': 35, 'B': 40, 'O': 15, 'AB': 10}
    for girls in range(601):
        if 5 * (1600 * w // 100 - girls) == 8 * girls:
            return Fraction(sum(share[g] for g in give if 'A' in give[g].split()) * (600 - girls), 100)
    return None

