"""ข้อ 30 — One 9 in each year, one in each ninth picture and nine on each of the days 29, 9 and 19.

``check`` writes out all file names; e is the last day in December."""
PARAMS = {'e': 24}
ANSWER = 357
VARIANTS = [{'e': 30}]


def solve(e=24):
    days = 9 + e
    return 9 * days + days + 9 * (1 + sum(d % 10 == 9 for d in range(1, e + 1)))


def check(e=24):
    names = [f'1911{d:02d}{k:02d}' for d in range(22, 31) for k in range(1, 10)]
    names += [f'1912{d:02d}{k:02d}' for d in range(1, e + 1) for k in range(1, 10)]
    return sum(x.count('9') for x in names)
