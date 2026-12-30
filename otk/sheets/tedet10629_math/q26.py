"""ข้อ 26 — 741 and 18.

``check`` builds the numbers digit by digit; s is the number of bars."""
from itertools import permutations

PARAMS = {'s': 9}
ANSWER = 723
VARIANTS = [{'s': 8}]


def solve(s=9):
    bars = (6, 2, 5, 5, 4, 5, 6, 3, 7, 6)
    good = [int(''.join(map(str, t))) for k in (2, 3, 4) for t in permutations(range(10), k) if t[0] and sum(bars[x] for x in t) == s]
    good = [n for n in good if n > 10]
    return max(good) - min(good)


def check(s=9):
    bars = dict(zip('0123456789', (6, 2, 5, 5, 4, 5, 6, 3, 7, 6)))
    done, todo = [], [(d, bars[d]) for d in '123456789']
    while todo:
        t, b = todo.pop()
        if b == s and int(t) > 10:
            done.append(int(t))
        todo += [(t + d, b + bars[d]) for d in bars if d not in t and b + bars[d] <= s]
    return max(done) - min(done)

