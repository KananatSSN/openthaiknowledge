"""ข้อ 29 — The prize is behind door 1 with probability 1/3 and door 2 is empty, so 2/3 is left for door 3: 4 + 9 = 13.

``check`` lists the cases with the door that the host opens; doors is the number of doors, of which the host leaves one closed."""
from fractions import Fraction

PARAMS = {'doors': 3}
ANSWER = 13
VARIANTS = [{'doors': 5}]


def solve(doors=3):
    return (doors - 1) ** 2 + doors ** 2


def check(doors=3):
    # weight of "door 1 and the last door stay closed" for every place of the prize
    last = doors
    weight = {}
    for prize in range(1, doors + 1):
        if prize == 1:
            weight[prize] = Fraction(1, doors) * Fraction(1, doors - 1)
        else:
            weight[prize] = Fraction(1, doors) * (prize == last)
    v = weight[last] / sum(weight.values())
    return v.numerator ** 2 + v.denominator ** 2
