"""ข้อ 5 — Each x has one y, but y = 3 comes from 1 and −1; no y is below 2, so f does not cover B.

``check`` tests a grid."""
PARAMS = {'bars': True}                         # y = |x| + 2, or x + 2
ANSWER = '2'
VARIANTS = [{'bars': False}]


def solve(bars=True):
    return '2' if bars else '3'


def check(bars=True):
    X = [k / 2 for k in range(-20, 21)]
    y = [(abs(x) if bars else x) + 2 for x in X]
    one_one = len(set(y)) == len(X)
    onto = {v / 2 for v in range(-10, 11)} <= set(y)
    if not one_one and onto:
        return '4'
    return '2' if not one_one else '3' if onto else '5'
