"""ข้อ 12 — A = 1, B = 2, C = 3, D = 4, E = 7, F = 6, G = 11, H = 8: G is the oldest.

``check`` tries every age of A; s are the sums."""
PARAMS = {'s': (3, 5, 7, 11, 13, 17, 19)}
ANSWER = 'G'
VARIANTS = [{'s': (3, 5, 7, 11, 13, 17, 25)}]


def solve(s=(3, 5, 7, 11, 13, 17, 19)):
    ages = [1]
    for v in s:
        ages.append(v - ages[-1])
    return 'ABCDEFGH'[ages.index(max(ages))]


def check(s=(3, 5, 7, 11, 13, 17, 19)):
    found = set()
    for a in range(1, 30):
        ages = [a]
        for v in s:
            ages.append(v - ages[-1])
        if min(ages) > 0 and ages[0] < ages[1]:
            found |= {k for k, v in zip('ABCDEFGH', ages) if v == max(ages)}
    return found.pop() if len(found) == 1 else 'ไม่พอ'

