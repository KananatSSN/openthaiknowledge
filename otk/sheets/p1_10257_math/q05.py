"""ข้อ 5 — moving the first two of five blocks to the end each time, the row is back after 5 moves.

The answer is the fewest moves of the first k blocks to the end before n blocks are back in order. ``solve`` uses n ÷ gcd(n, k); ``check`` moves the blocks."""

PARAMS = {'n': 5, 'k': 2}
ANSWER = 5
VARIANTS = [{'n': 6}, {'k': 3}, {'n': 8, 'k': 6}]


def solve(n=5, k=2):
    from math import gcd
    return n // gcd(n, k)


def check(n=5, k=2):
    start = list(range(n))
    row = start[k:] + start[:k]
    moves = 1
    while row != start:
        row = row[k:] + row[:k]
        moves += 1
    return moves
