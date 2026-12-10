"""ข้อ 14 — with 1 tablespoon = 15, 1 teaspoon = 5 and 1 cup = 240 cm³: 45 + 2.5 + 30 + 2.5 = 80 cm³.

The answer is the volume. The unit sizes are not printed; standard measures are used. ``check`` converts each ingredient."""

from fractions import Fraction

PARAMS = {'tbsp': 3, 'tsp': (1, 1), 'cup': (1, 8)}
ANSWER = 80
VARIANTS = [{'tbsp': 5}, {'cup': (1, 4)}, {'tsp': (2, 1)}]
NOTE = 'Soy sauce and lime are ½ teaspoon each; ``tsp`` holds their counts of half teaspoons.'


def solve(tbsp=3, tsp=(1, 1), cup=(1, 8)):
    v = 15 * tbsp + 5 * Fraction(1, 2) * sum(tsp) + 240 * Fraction(*cup)
    return int(v) if v.denominator == 1 else float(v)


def check(tbsp=3, tsp=(1, 1), cup=(1, 8)):
    units = {"tbsp": 15, "tsp": 5, "cup": 240}
    items = [("tbsp", tbsp), ("tsp", tsp[0] / 2), ("cup", cup[0] / cup[1]), ("tsp", tsp[1] / 2)]
    v = sum(units[u] * q for u, q in items)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
