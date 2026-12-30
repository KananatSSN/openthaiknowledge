"""ข้อ 1 — 700 in 742. The answer is the option number.

``check`` takes the digit away and compares; o lists the numbers and the place of the 7 from the right."""
PARAMS = {'o': ((273, 1), (537, 0), (742, 2), (972, 1), (987, 0))}
ANSWER = 3
VARIANTS = [{'o': ((273, 1), (742, 2), (537, 0), (972, 1), (987, 0))}]


def solve(o=((273, 1), (537, 0), (742, 2), (972, 1), (987, 0))):
    v = [7 * 10 ** p for _, p in o]
    return v.index(max(v)) + 1


def check(o=((273, 1), (537, 0), (742, 2), (972, 1), (987, 0))):
    lost = []
    for n, p in o:
        s = str(n)
        k = len(s) - 1 - p
        lost.append(n - int(s[:k] + '0' + s[k + 1:]) if s[k] == '7' else None)
    return lost.index(max(lost)) + 1

