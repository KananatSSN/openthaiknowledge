"""ข้อ 15 — 20, 31, 28, 35 and 21. The answer is the option number.

``check`` takes the free squares from 45; o lists the squares each piece covers."""
PARAMS = {'o': ('54281', '54679', '48637', '58679', '46317')}
ANSWER = 4
VARIANTS = [{'o': ('54281', '58679', '48637', '54679', '46317')}]


def solve(o=('54281', '54679', '48637', '58679', '46317')):
    s = [sum(map(int, p)) for p in o]
    return s.index(max(s)) + 1


def check(o=('54281', '54679', '48637', '58679', '46317')):
    grid = '542863179'
    free = [sum(int(ch) for ch in grid if ch not in p) for p in o]
    return min(range(1, 6), key=lambda k: free[k - 1])

