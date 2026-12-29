"""ข้อ 24 — Two of the six different doughnuts to each child: 6!/(2!)³ = 90.

``check`` gives every doughnut to a child."""
from itertools import product
from math import factorial

PARAMS = {'children': 3, 'each': 2}
ANSWER = 90
VARIANTS = [{'children': 2}, {'children': 2, 'each': 4}, {'children': 4}]


def solve(children=3, each=2):
    return factorial(children * each) // factorial(each) ** children


def check(children=3, each=2):
    return sum(all(s.count(c) == each for c in range(children))
               for s in product(range(children), repeat=children * each))
