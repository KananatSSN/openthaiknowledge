"""ข้อ 26 — A, B, F, D, C, E, then again. The answer is the option number.

``check`` plays all moves; o lists the options."""
PARAMS = {'o': 'ABCDEF'}
ANSWER = 4
VARIANTS = [{'o': 'BCDEFA'}]


def solve(o='ABCDEF'):
    move = {'A': 1, 'B': -2, 'C': 2, 'D': -1, 'E': 2, 'F': 4}
    round_trip = ['A']
    while True:
        x = 'ABCDEF'[('ABCDEF'.index(round_trip[-1]) + move[round_trip[-1]]) % 6]
        if x == 'A':
            break
        round_trip.append(x)
    return o.index(round_trip[999 % len(round_trip)]) + 1


def check(o='ABCDEF'):
    at = 0
    for _ in range(999):
        at = (at + (1, -2, 2, -1, 2, 4)[at]) % 6
    return o.find(chr(65 + at)) + 1

