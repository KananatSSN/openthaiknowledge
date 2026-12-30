"""ข้อ 29 — △ + □ is 7 or 17: 8 + 2 pairs.

``check`` solves for the last digit instead; c is the code with ? for a missing digit."""
from itertools import product

PARAMS = {'c': '8882?23468?82'}
ANSWER = 10
VARIANTS = [{'c': '8882?234?8?82'}]


def solve(c='8882?23468?82'):
    count = 0
    for d in product('0123456789', repeat=c.count('?')):
        fill = iter(d)
        x = [int(next(fill) if a == '?' else a) for a in c]
        count += (10 - (sum(x[0:12:2]) + 3 * sum(x[1:12:2])) % 10) % 10 == x[12]
    return count


def check(c='8882?23468?82'):
    left = {0: 1}                              # weighted sum of ten and rest: number of ways
    for k, a in enumerate(c):
        weight = 3 if k % 2 else 1
        new = {}
        for total, n in left.items():
            for d in (range(10) if a == '?' else (int(a),)):
                t = (total + weight * d) % 10
                new[t] = new.get(t, 0) + n
        left = new
    return left[0]

