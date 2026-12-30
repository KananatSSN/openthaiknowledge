"""ข้อ 28 — C + 2A = 9, 2B + C = 11 and so A = 1, B = 2, C = 7.

``check`` tries all digits; w is the third number CBA."""
from itertools import permutations

PARAMS = {'w': 'CBA'}
ANSWER = 127
VARIANTS = [{'w': 'ABC'}]


def solve(w='CBA'):
    # as a sum of place values: ABC + BCA + w − 110A = 1009
    place = {'A': 100 + 1 - 110, 'B': 10 + 100, 'C': 1 + 10}
    for letter, v in zip(w, (100, 10, 1)):
        place[letter] += v
    for A in range(1, 9):
        for B in range(1, 9):
            C, rest = divmod(1009 - A * place['A'] - B * place['B'], place['C'])
            if rest == 0 and 0 < C < 9 and len({A, B, C}) == 3:
                return 100 * A + 10 * B + C
    return None


def check(w='CBA'):
    out = []
    for p in permutations('12345678', 3):
        v = dict(zip('ABC', p))
        num = lambda s: int(''.join(v.get(x, x) for x in s))
        if num('ABC') + num('BCA') + num(w) == num('1AA9'):
            out.append(num('ABC'))
    return out[0] if len(out) == 1 else None

