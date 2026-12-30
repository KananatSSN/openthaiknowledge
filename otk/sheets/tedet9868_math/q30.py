"""ข้อ 30 — A = 9, B = 8, E = 3 and F = 1; C and D are 4 and 6 in either order.

``check`` adds column by column; r shows the sum without the point."""
from itertools import permutations

PARAMS = {'r': 'F0AC00'}
ANSWER = 216
VARIANTS = [{'r': 'F0CD00'}]


def solve(r='F0AC00'):
    found = set()
    for p in permutations(range(1, 10), 6):
        a, b, c, d, e, f = p
        digit = dict(zip('ABCDEF0', [*p, 0]))
        total = 0
        for x in r:
            total = 10 * total + digit[x]
        if 11111 * a + 1111 * b + 111 * c + 11 * d + e == total:
            found.add(a * b * e * f)
    assert len(found) == 1
    return found.pop()


def check(r='F0AC00'):
    found = set()
    for a, b, c, d in permutations(range(1, 10), 4):
        # the column of tenths ends in r's last sign, which is 0
        e = -(a + b + c + d) % 10
        if e in (0, a, b, c, d):
            continue
        digit, carry, good = {'A': a, 'B': b, 'C': c, 'D': d, 'E': e, '0': 0}, 0, True
        columns = [(a, b, c, d, e), (a, b, c, d), (a, b, c), (a, b), (a,)]
        for column, sign in zip(columns, r[:0:-1]):
            carry += sum(column)
            good = good and carry % 10 == digit[sign]
            carry //= 10
        if good and carry not in (0, a, b, c, d, e):
            found.add(a * b * e * carry)
    return found.pop() if len(found) == 1 else None
