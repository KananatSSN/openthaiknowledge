"""ข้อ 1 — 18 of 70 oranges rot and 52 remain, so rotten : remaining = 18 : 52 (option 2).

The answer is (rotten, remaining). ``check`` counts one by one."""

PARAMS = {'total': 70, 'bad': 18}
ANSWER = (18, 52)
VARIANTS = [{'bad': 25}, {'total': 100}, {'total': 48, 'bad': 6}]


def solve(total=70, bad=18):
    return (bad, total - bad)


def check(total=70, bad=18):
    good = sum(1 for i in range(total) if i >= bad)
    return (bad, good)
