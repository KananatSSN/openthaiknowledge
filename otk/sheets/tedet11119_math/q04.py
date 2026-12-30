"""ข้อ 4 — Seven stages.

``check`` tries the time of a stage; t is the time from Mo Chit to Siam."""
from fractions import Fraction

PARAMS = {'t': 14}
ANSWER = 2
VARIANTS = [{'t': 21}]


def solve(t=14):
    return Fraction(t, 9 - 2)


def check(t=14):
    line = ['Lat Phrao', 'Mo Chit', 'Saphan Khwai', 'Ari', 'Sanam Pao', 'Victory Monument', 'Phaya Thai', 'Ratchathewi', 'Siam', 'Chit Lom', 'Phloen Chit']
    for x in range(1, 99):
        at = {s: k * x for k, s in enumerate(line)}
        if at['Siam'] - at['Mo Chit'] == t:
            return x
    return None

