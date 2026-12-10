"""ข้อ 5 — after the k-th molt (day 10k) the graph reads 4, 10, 18, …: each period adds 2 and each molt jumps by 2k, so the value
after molt k is k(k + 3); day 70 gives 70 mg.

The answer is the weight. The graph is read as the transcript describes it. ``check`` steps the growth period by period."""

PARAMS = {'day': 70, 'grow': 2}
ANSWER = 70
VARIANTS = [{'day': 50}, {'day': 100}, {'day': 30, 'grow': 2}]
NOTE = 'The growth pattern is read from the graph as the transcript describes it.'


def solve(day=70, grow=2):
    k = day // 10
    return k * (k + 3) * grow // 2


def check(day=70, grow=2):
    w = 0
    for k in range(1, day // 10 + 1):
        w += grow                                   # straight rise through the period
        w += grow * k                               # jump at the molt
    return w
