"""ข้อ 21 — t = 0.45, m = 0.40 and c = 0.50, so m < t < c, which is not among the four options.

``check`` goes through the table; head is the number of people with headache only."""
PARAMS = {'head': 20}
ANSWER = 'm < t < c'
VARIANTS = [{'head': 28}]


def solve(head=20):
    values = {'t': 25 + 20, 'm': head + 20, 'c': 30 + 20}
    return ' < '.join(sorted(values, key=values.get))


def check(head=20):
    table = {'t': 25, 'm': head, 'c': 30, 'tm': 5, 'mc': 5, 'tc': 5, 'tmc': 10}
    total = {k: sum(n for s, n in table.items() if k in s) for k in 'tmc'}
    assert len(set(total.values())) == 3
    return ' < '.join(k for _, k in sorted((v, k) for k, v in total.items()))
