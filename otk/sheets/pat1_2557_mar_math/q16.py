"""ข้อ 16 — without 7 there are 8·9·9 = 648 numbers, and without 5 and 7 there are 7·8·8 = 448: 648 − 448 = 200.

Numbers of n digits with ``need`` somewhere and ``ban`` nowhere. ``check`` lists them."""
PARAMS = {'n': 3, 'need': 5, 'ban': 7}
ANSWER = 200
VARIANTS = [{'n': 2}, {'n': 4}, {'need': 0}]


def solve(n, need, ban):
    def rows(out):
        return (9 - len(out - {0})) * (10 - len(out)) ** (n - 1)
    return rows({ban}) - rows({ban, need})


def check(n, need, ban):
    return sum(str(need) in str(v) and str(ban) not in str(v) for v in range(10 ** (n - 1), 10 ** n))
