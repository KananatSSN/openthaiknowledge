"""ข้อ 6 — 300 pupils; Thai and science share 100 − 35 − 15 − 12 − 6 = 32%; social studies (12%, 36) is 6 fewer than Thai (42 = 14%), so science is
18% (54), 12 more than Thai.

The answer is science − Thai. ``check`` counts pupils."""

PARAMS = {'n': 300, 'known': (35, 15, 12, 6), 'gap': 6}
ANSWER = 12
VARIANTS = [{'gap': 3}, {'n': 600, 'gap': 12}, {'known': (30, 20, 12, 6)}]


def solve(n=300, known=(35, 15, 12, 6), gap=6):
    rest = 100 - sum(known)
    thai = known[2] + gap * 100 / n
    return round((rest - 2 * thai) * n / 100)


def check(n=300, known=(35, 15, 12, 6), gap=6):
    social = n * known[2] // 100
    thai = social + gap
    sci = n * (100 - sum(known)) // 100 - thai
    return sci - thai
