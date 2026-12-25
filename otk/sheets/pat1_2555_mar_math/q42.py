"""ข้อ 42 — the mode is 3 and the mean (31 + x)/7. x ≤ 3: median 3, not all different. 3 < x < 5: the median is x, and 2x = 3 + (31 + x)/7 gives x = 4.
x ≥ 5: the median is 5, and the mean 7 gives x = 18 (4 would give −3). The sum is 22.

``data`` are the six numbers. ``check`` walks x in 65ths, as x can only be a whole number, a fifth or a
13th."""
from fractions import Fraction

PARAMS = {'data': (11, 3, 6, 3, 5, 3)}
ANSWER = 22
VARIANTS = [{'data': (11, 3, 6, 3, 6, 3)}, {'data': (2, 2, 2, 5, 8, 9)}, {'data': (4, 4, 4, 9, 10, 12)}]


def solve(data):
    s = sorted(data)                                      # the mode is s[0], three times
    m, total = s[0], sum(s)
    found = set()
    for med in ('x', s[3]):
        # the three in some order: one of them is the average of the other two
        for mid in range(3):
            # each of mode, median, mean as (constant, coefficient of x)
            vals = [(Fraction(m), Fraction(0)), (Fraction(0), Fraction(1)) if med == 'x' else (Fraction(med), Fraction(0)),
                    (Fraction(total, 7), Fraction(1, 7))]
            others = [v for i, v in enumerate(vals) if i != mid]
            c = 2 * vals[mid][0] - others[0][0] - others[1][0]
            k = 2 * vals[mid][1] - others[0][1] - others[1][1]
            if k:
                x = -c / k
                fits = m < x < s[3] if med == 'x' else x >= s[3]
                if fits and len({v[0] + v[1] * x for v in vals}) == 3:
                    found.add(x)
    return sum(found)


def check(data):
    total = 0
    for k in range(-2600, 6500):
        x = Fraction(k, 65)
        s = sorted(data + (x,))
        counts = {v: s.count(v) for v in s}
        top = [v for v, n in counts.items() if n == max(counts.values())]
        three = sorted((Fraction(sum(s)) / 7, Fraction(s[3]), Fraction(top[0])))
        if len(top) == 1 and len(set(three)) == 3 and three[1] - three[0] == three[2] - three[1]:
            total += x
    return total
