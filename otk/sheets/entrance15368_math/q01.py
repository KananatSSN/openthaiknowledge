"""ข้อ 1 — A ∩ B lies inside C, so 49 = 25 + 23 + n(B) − 7 − 10.

``check`` tries sizes for the regions."""
PARAMS = {'union': 49, 'bc': 7}
ANSWER = 18
VARIANTS = [{'union': 45}, {'bc': 9}]


def solve(union=49, bc=7):
    return union - (25 + 23 - bc - 10)


def check(union=49, bc=7):
    sizes = set()
    for all3 in range(0, min(bc, 10) + 1):
        only_a, ac = 25 - 10, 10 - all3         # nothing is in A and B but not C
        for only_b in range(0, 60):
            only_c = 23 - all3 - ac - (bc - all3)
            if only_c >= 0 and only_a + ac + all3 + (bc - all3) + only_b + only_c == union:
                sizes.add(only_b + bc)
    out, = sizes
    return out
