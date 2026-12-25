"""ข้อ 43 — every number is in five sums, so all six add to 1470/5 = 294. a + b = 37 and e + f = 155 leave c + d = 102.

``sums`` are the 15 sums. ``check`` finds the six numbers."""
from itertools import combinations

PARAMS = {'sums': (37, 50, 67, 72, 80, 89, 95, 97, 102, 110, 112, 125, 132, 147, 155)}
ANSWER = 102


def pairs(numbers):
    return tuple(sorted(x + y for x, y in combinations(numbers, 2)))


VARIANTS = [{'sums': pairs(six)} for six in ((1, 2, 4, 8, 16, 32), (3, 5, 11, 20, 41, 77), (2, 7, 9, 25, 40, 71))]


def solve(sums):
    return sum(sums) // 5 - sums[0] - sums[-1]


def check(sums):
    out = set()
    for bc in sums[2:]:                                   # a + b and a + c are the two smallest
        a, rest = divmod(sums[0] + sums[1] - bc, 2)
        if rest or a < 1:
            continue
        found = [a, sums[0] - a, sums[1] - a]
        while len(found) < 6:
            left = list(sums)
            for s in pairs(found):
                if s not in left:
                    break
                left.remove(s)
            else:
                found.append(left[0] - a)                 # the smallest sum left is a and the next number
                continue
            break
        if len(found) == 6 and pairs(found) == tuple(sums):
            out.add(found[2] + found[3])
    return out.pop() if len(out) == 1 else None
