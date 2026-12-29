"""ข้อ 29 — Each of the 8 pieces is used or not, and at least one is used: 2⁸ − 1 = 255; all together they make 688.

``check`` counts the ways for each price from 1 to 688 baht; the parameter is the set of pieces."""
PARAMS = {'pieces': (500, 100, 50, 20, 10, 5, 2, 1)}
ANSWER = 255
VARIANTS = [{'pieces': (100, 50, 20, 10, 5, 2)}]


def solve(pieces=(500, 100, 50, 20, 10, 5, 2, 1)):
    return 2 ** len(pieces) - 1


def check(pieces=(500, 100, 50, 20, 10, 5, 2, 1)):
    ways = [1] + [0] * 688
    for v in pieces:
        for price in range(688, v - 1, -1):
            ways[price] += ways[price - v]
    return sum(ways[1:])
