"""ข้อ 53 — 0.4 · 5 − 0.6 · 3 = 0.2 and 0.4 · 2 − 0.6 · 1 = 0.2.

``check`` compares whole multiples of the scores."""
PARAMS = {'w': (40, 60)}
ANSWER = '3'
VARIANTS = [{'w': (50, 50)}, {'w': (30, 70)}]


def solve(w=(40, 60)):
    gap = w[0] * (5 - 2) + w[1] * (-3 + 1)
    return '3' if gap == 0 else '1' if gap > 0 else '2'


def check(w=(40, 60)):
    def mean(mid, end):                         # 35 times the weighted standard score
        return w[0] * 5 * (mid - 62) + w[1] * 7 * (end - 55)
    a, b = mean(97, 40), mean(76, 50)
    return '3' if a == b else '1' if a > b else '2'
