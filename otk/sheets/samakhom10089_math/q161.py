"""ข้อ 161 — Each member of A goes to one of 3 images or is left out: 4⁴ − 1 = 255.

``check`` adds the functions over all subsets; the parameters are the sizes of A and B."""
from itertools import combinations, product

PARAMS = {'a': 4, 'b': 3}
ANSWER = 255
VARIANTS = [{'a': 3, 'b': 4}]


def solve(a=4, b=3):
    return (b + 1) ** a - 1


def check(a=4, b=3):
    found = {tuple(zip(C, image)) for k in range(1, a + 1) for C in combinations(range(a), k) for image in product(range(b), repeat=k)}
    return len(found)
