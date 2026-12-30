"""ข้อ 18 — 160, 194 and 141. The answer is the option number.

``check`` adds the digits by their places; t lists the tables A, B and C."""
PARAMS = {'t': ((3, 4, 4, 6), (5, 7, 1, 3), (2, 6, 3, 1))}
ANSWER = 4
VARIANTS = [{'t': ((5, 7, 1, 3), (3, 4, 4, 6), (2, 6, 3, 1))}]


def solve(t=((3, 4, 4, 6), (5, 7, 1, 3), (2, 6, 3, 1))):
    total = {x: 10 * a + b + 10 * c + d + 10 * a + c + 10 * b + d for x, (a, b, c, d) in zip('ABC', t)}
    return ('ABC', 'ACB', 'BCA', 'BAC', 'CAB').index(''.join(sorted(total, key=total.get, reverse=True))) + 1


def check(t=((3, 4, 4, 6), (5, 7, 1, 3), (2, 6, 3, 1))):
    s = [20 * a + 11 * (b + c) + 2 * d for a, b, c, d in t]
    for k, order in enumerate(((0, 1, 2), (0, 2, 1), (1, 2, 0), (1, 0, 2), (2, 0, 1)), 1):
        if s[order[0]] > s[order[1]] > s[order[2]]:
            return k
    return None

