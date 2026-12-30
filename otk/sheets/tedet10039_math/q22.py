"""ข้อ 22 — A and D. The answer is the option number.

``check`` reads the table by age."""
PARAMS = {'o': ['AB', 'AC', 'AD', 'BCD', 'ABCD']}
ANSWER = 3
VARIANTS = [{'o': ['AC', 'AD', 'BCD', 'ABCD', 'AB']}]


def solve(o=['AB', 'AC', 'AD', 'BCD', 'ABCD']):
    small = [49, 49, 55, 55, 55, 55, 55, 49, 49]
    middle = [100, 100, 125, 125, 125, 113, 100, 90, 85]
    large = [150, 150, 185, 185, 185, 170, 150, 135, 130]
    true = {'A': small[2] * 5 == 275, 'B': large[1] + large[7] == 335,
            'C': all(r[k] > r[k + 1] for r in (small, middle, large) for k in range(4, 8)), 'D': 7 * max(middle) <= 1000}
    return o.index(''.join(k for k, t in true.items() if t)) + 1


def check(o=['AB', 'AC', 'AD', 'BCD', 'ABCD']):
    table = {2: (49, 100, 150), 3: (49, 100, 150), 4: (55, 125, 185), 5: (55, 125, 185), 6: (55, 125, 185), 7: (55, 113, 170), 8: (55, 100, 150), 9: (49, 90, 135), 10: (49, 85, 130)}
    falls = all(b < a for m in range(6, 10) for a, b in zip(table[m], table[m + 1]))
    enough = not any(7 * row[1] > 1000 for row in table.values())
    holds = [sum(table[4][0] for _ in range(5)) == 275, table[3][2] + table[9][2] == 335, falls, enough]
    return next(k for k, s in enumerate(o, 1) if [c in s for c in 'ABCD'] == holds)

