"""ข้อ 19 — One A is seen, so 2 of the 5 covered letters are A.

``check`` takes the open letters away; seen are the open letters."""
PARAMS = {'seen': 'CCBA'}
ANSWER = 0.4
TOL = 1e-09
VARIANTS = [{'seen': 'CCBB'}]


def solve(seen='CCBA'):
    return (3 - seen.count('A')) / (9 - len(seen))


def check(seen='CCBA'):
    box = list('AAABBBCCC')
    for c in seen:
        box.remove(c)
    return sum(c == 'A' for c in box) / len(box)

