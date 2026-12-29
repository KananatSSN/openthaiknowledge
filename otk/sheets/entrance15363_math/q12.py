"""ข้อ 12 — |A ∩ B| = 6; C − A is largest when only the 2 shared members of C are in A: 3, and B − A has room for them.

``check`` tries every way of spreading C over the regions."""
PARAMS = {'union': 16, 'a': 8, 'b': 14, 'c': 5, 'all3': 2}
ANSWER = 18
VARIANTS = [{'c': 6}, {'all3': 1}]


def solve(union=16, a=8, b=14, c=5, all3=2):
    return (a + b - union) * (c - all3)


def check(union=16, a=8, b=14, c=5, all3=2):
    both = a + b - union
    best = 0
    for in_a in range(a - both + 1):
        for in_b in range(b - both + 1):
            outside = c - all3 - in_a - in_b
            if outside >= 0 and all3 <= both:
                best = max(best, both * (in_b + outside))
    return best
