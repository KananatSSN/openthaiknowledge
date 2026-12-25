"""ข้อ 44 — 28 − 14 + x = 16 gives 2 in all three clubs. Only one club: 8 − 5 − 3 + 2 = 2, 10 − 5 − 6 + 2 = 1 and 10 − 3 − 6 + 2 = 3. 2·1·3 = 6.

``n`` people; ``one`` are the club sizes (academic, sport, music) and ``two`` the pairs (academic–sport, academic–music,
sport–music). ``check`` tries the number in all three."""
PARAMS = {'n': 16, 'one': (8, 10, 10), 'two': (5, 3, 6)}
ANSWER = 6
VARIANTS = [{'n': 15}, {'n': 20, 'one': (9, 11, 12), 'two': (5, 4, 6)}, {'n': 12, 'one': (6, 7, 8), 'two': (3, 4, 4)}]


def solve(n, one, two):
    x = n - sum(one) + sum(two)
    (a, s, m), (p, q, r) = one, two
    return (a - p - q + x) * (s - p - r + x) * (m - q - r + x)


def check(n, one, two):
    out = []
    for x in range(min(two) + 1):
        p, q, r = (v - x for v in two)                    # exactly two clubs
        only = (one[0] - p - q - x, one[1] - p - r - x, one[2] - q - r - x)
        if min(only) >= 0 and sum(only) + p + q + r + x == n:
            out.append(only[0] * only[1] * only[2])
    return out[0] if len(out) == 1 else None
