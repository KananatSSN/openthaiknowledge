"""ข้อ 26 — 6 zeros, 11 ones, 1 two, 3 threes and 2 fours.

``check`` splits the rows into runs; w is the fifth row."""
from itertools import groupby
from math import prod

PARAMS = {'w': '10010'}
ANSWER = 396
VARIANTS = [{'w': '11000'}]


def solve(w='10010'):
    rows = ['11110', '10001', '10001', '11110', w, '10001']
    count = [0] * 6
    for row in rows:
        if row[0] == '1':
            count[0] += 1
        for _, run in groupby(row):
            count[len(list(run))] += 1
    return count[0] * count[1] * count[2] * count[3] * count[4]


def check(w='10010'):
    count = {}
    for row in ('11110', '10001', '10001', '11110', w, '10001'):
        colour, length = '0', 0                  # a row starts with the white cells
        for ch in row:
            if ch != colour:
                count[length] = count.get(length, 0) + 1
                colour, length = ch, 0
            length += 1
        count[length] = count.get(length, 0) + 1
    return prod(count.get(k, 0) for k in range(5))

