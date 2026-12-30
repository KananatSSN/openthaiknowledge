"""ข้อ 1 — The shortest time comes first: 10.37, 10.51, 11.03, 11.20.

``check`` takes the fastest runner again and again; k is the time of เขม."""
PARAMS = {'k': 11.03}
ANSWER = 'เงาะ กานต์ เขม คิม'
VARIANTS = [{'k': 11.3}]


def solve(k=11.03):
    t = {'กานต์': 10.51, 'เขม': k, 'คิม': 11.20, 'เงาะ': 10.37}
    return ' '.join(sorted(t, key=t.get))


def check(k=11.03):
    t = [(1051, 'กานต์'), (round(100 * k), 'เขม'), (1120, 'คิม'), (1037, 'เงาะ')]
    out = []
    while t:
        t, first = [x for x in t if x != min(t)], min(t)
        out.append(first[1])
    return ' '.join(out)

