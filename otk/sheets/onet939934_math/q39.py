"""ข้อ 39 — x̄ = 7 and the deviations have the squares 25, 9, 1, 1, 4. For a sample s = √(40/4) = 3.16, so (3.84, 10.16) holds four of the five values: 80%.

``check`` compares squares of the deviations with s². (Dividing by n instead, s = 2.83, would leave three values, 60%; the question speaks of a sample and gives √10.)"""
from math import sqrt

PARAMS = {'sample': True}
ANSWER = 80
VARIANTS = [{'sample': False}]
DATA = (2, 10, 6, 8, 9)


def solve(sample=True):
    s = sqrt(40 / (4 if sample else 5))
    return 100 * sum(7 - s < x < 7 + s for x in DATA) / 5


def check(sample=True):
    m = sum(DATA) / len(DATA)
    squares = [(x - m) ** 2 for x in DATA]
    return sum(q * (len(DATA) - sample) < sum(squares) for q in squares) * 100 / len(DATA)
