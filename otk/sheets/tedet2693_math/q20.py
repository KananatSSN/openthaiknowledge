"""ข้อ 20 — Three times the recipe: 630 g flour, 825 g butter and sugar, 15 ml salt, 2.4 teaspoons of baking powder. The answer is the option number.

``check`` adds the recipe three times; o lists what the options speak about and their amounts."""
from fractions import Fraction

PARAMS = {'o': (('pieces', 15), ('flour', 330), ('butter and sugar', 550), ('salt', 15), ('baking powder over', 15))}
ANSWER = 4
VARIANTS = [{'o': (('pieces', 15), ('salt', 15), ('butter and sugar', 550), ('flour', 330), ('baking powder over', 15))}]


def solve(o=(('pieces', 15), ('flour', 330), ('butter and sugar', 550), ('salt', 15), ('baking powder over', 15))):
    times = Fraction(15 * 2, 10)
    spoon = Fraction(15, 3)
    real = {'pieces': 30, 'flour': 210 * times, 'butter and sugar': 275 * times, 'salt': spoon * times}
    powder = Fraction(4, 5) * spoon * times
    fit = [k for k, (x, v) in enumerate(o, 1) if (powder > v if x == 'baking powder over' else real[x] == v)]
    return fit[0] if len(fit) == 1 else None


def check(o=(('pieces', 15), ('flour', 330), ('butter and sugar', 550), ('salt', 15), ('baking powder over', 15))):
    made = flour = sweet = salt = powder = 0
    while made < 15 * 2:
        made, flour, sweet, salt, powder = made + 10, flour + 100 + 110, sweet + 125 + 150, salt + 5, powder + 4
    truth = {'pieces': made, 'flour': flour, 'butter and sugar': sweet, 'salt': salt}
    for k, (x, v) in enumerate(o, 1):
        if truth.get(x) == v or x == 'baking powder over' and powder > v:
            return k

