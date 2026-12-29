"""ข้อ 48 — Statistics leave out facts that only the problem itself can give. The scales of the axes need not be equal,
charts do not make data more correct, and a register can be out of date.

``check`` has one small example against each claim."""
PARAMS = {'every': False}                       # statement 2 says that statistics settle every problem
ANSWER = '2'
VARIANTS = [{'every': True}]


def solve(every=False):
    return 'ไม่มี' if every else '2'


def check(every=False):
    bars = (3, 7, 5)
    one = any((a < b) != (s * a < s * b) for s in (0.1, 2, 10) for a in bars for b in bars)      # does a new scale change the order?
    a, b = (1, 1, 3, 3), (2 - 2 ** 0.5, 2, 2, 2 + 2 ** 0.5)      # equal mean and variance, different people

    def facts(v):
        m = sum(v) / 4
        return round(m, 9), round(sum((x - m) ** 2 for x in v) / 4, 9)
    settled = not (facts(a) == facts(b) and a != b)
    wrong = (3, 70, 5)                          # 7 written as 70
    chart = [v / 10 for v in wrong]
    three = [v * 10 for v in chart] == list(bars)
    ages, register = (20, 41, 33), (20, 40, 33)                  # one entry a year old
    four = sum(ages) == sum(register)
    return ', '.join(str(i) for i, v in enumerate((one, settled == every, three, four), 1) if v) or 'ไม่มี'
