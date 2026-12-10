"""ข้อ 10 — the three lines through the centre need the other six numbers in three pairs of equal sum, which works for a centre of 1, 4
or 7: 3 ways.

The answer is the number of possible centres. ``check`` tries every arrangement."""

PARAMS = {'n': 7}
ANSWER = 3
VARIANTS = [{'n': 9}, {'n': 5}, {'n': 11}]
NOTE = 'Variants put 1 to n (odd) in a centre circle and (n − 1)/2 lines through it.'


def solve(n=7):
    out = 0
    for c in range(1, n + 1):
        rest = [x for x in range(1, n + 1) if x != c]
        if (sum(rest) * 2) % (n - 1) == 0:
            target = 2 * sum(rest) // (n - 1)
            if sorted(rest) == sorted(target - x for x in rest):
                out += 1
    return out


def check(n=7):
    from itertools import permutations
    cs = set()
    for p in permutations(range(1, n + 1)):
        c, rest = p[0], p[1:]
        pairs = [rest[i] + rest[i + 1] for i in range(0, len(rest), 2)]
        if len(set(pairs)) == 1:
            cs.add(c)
    return len(cs)
