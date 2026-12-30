"""ข้อ 18 — History 216, novels 186, languages 198.

``check`` adds per student group; g is the 60 percent of girls."""
from fractions import Fraction

PARAMS = {'g': 60}
ANSWER = 216
VARIANTS = [{'g': 25}]


def solve(g=60):
    return Fraction(6 * max(g * f + (100 - g) * m for f, m in ((40, 30), (35, 25), (25, 45))), 100)


def check(g=60):
    girls, boys = 600 * g // 100, 600 - 600 * g // 100
    books = {'history': (40, 30), 'novel': (35, 25), 'language': (25, 45)}
    return round(max(girls * f / 100 + boys * m / 100 for f, m in books.values()), 9)

