"""ข้อ 17 — A is wrong for OPPO, and for C 211.8 million would be needed, not 200. The answer is the option number.

``check`` works in tenths of a million; o lists the options."""
PARAMS = {'o': ('AB', 'AC', 'BD', 'CD', 'BCD')}
ANSWER = 3
VARIANTS = [{'o': ('AB', 'BD', 'AC', 'CD', 'BCD')}]


SALES = {'Samsung': (68.3, 61.0, 58.2, 52.1, 73.3), 'Apple': (77.5, 46.5, 49.2, 70.0, 58.5),
         'Xiaomi': (44.5, 39.5, 29.6, 40.5, 33.2), 'OPPO': (38.1, 26.2, 20.8, 21.4, 24.8)}


def solve(o=('AB', 'AC', 'BD', 'CD', 'BCD')):
    right = ''
    if {x for x, v in SALES.items() if v[4] > v[0]} == {'Samsung', 'OPPO'}:
        right += 'A'
    if [x for x, v in SALES.items() if v[3] < v[2]] == ['Samsung']:
        right += 'B'
    if sum(v[4] for v in SALES.values()) + 200 >= sum(v[0] + v[1] for v in SALES.values()):
        right += 'C'
    jump = max(range(1, 5), key=lambda k: abs(SALES['Apple'][k] - SALES['Apple'][k - 1]))
    if round(abs(SALES['Samsung'][jump] - SALES['Samsung'][jump - 1]), 1) == 7.3:
        right += 'D'
    return o.index(right) + 1


def check(o=('AB', 'AC', 'BD', 'CD', 'BCD')):
    s, a, x, p = ([round(10 * v) for v in SALES[n]] for n in ('Samsung', 'Apple', 'Xiaomi', 'OPPO'))
    facts = {'A': s[4] > s[0] and p[4] > p[0] and a[4] <= a[0] and x[4] <= x[0]}
    facts['B'] = s[3] < s[2] and a[3] >= a[2] and x[3] >= x[2] and p[3] >= p[2]
    facts['C'] = s[0] + s[1] + a[0] + a[1] + x[0] + x[1] + p[0] + p[1] - s[4] - a[4] - x[4] - p[4] <= 2000
    steps = [(abs(a[k] - a[k - 1]), abs(s[k] - s[k - 1])) for k in range(1, 5)]
    facts['D'] = max(steps)[1] == 73
    return next(k for k, t in enumerate(o, 1) if all(facts[c] == (c in t) for c in 'ABCD'))

