"""ข้อ 21 — Father 49, mother 36, daughter 13, son 9 (father 36 and mother 18 also gives a son of 9, but then the mother would be 9 years
older; father 64 and mother 24 gives a daughter of 10 and a son of 6, which is no option).

``check`` tries all ages; gap is the smallest age difference between a parent and a child."""
PARAMS = {'gap': 15}
ANSWER = (9,)
VARIANTS = [{'gap': 14}]


def solve(gap=15):
    out = set()
    for r in range(4, 10):
        a, b = divmod(r * r, 10)
        mother = a * b
        daughter, son = a + b, sum(divmod(mother, 10))
        if mother - max(daughter, son) >= gap and son > 0:
            out.add(son)
    return tuple(sorted(out))


def check(gap=15):
    out = set()
    for father in range(10, 100):
        if any(k * k == father for k in range(1, 10)):
            digits = [int(c) for c in str(father)]
            mother = digits[0] * digits[1]
            son = sum(int(c) for c in str(mother))
            if son and mother >= gap + son and mother >= gap + sum(digits):
                out.add(son)
    return tuple(sorted(out))

