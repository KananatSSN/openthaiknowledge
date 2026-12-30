"""ข้อ 21 — a⁵ < a⁴ needs a < 1, and a < a⁵ needs −1 < a < 0 or a > 1: together −1 < a < 0.

``check`` collects the numbers of a net; p is the exponent 5, with p − 1 on the right."""
PARAMS = {'p': 5}
ANSWER = '−1 < a < 0'
VARIANTS = [{'p': 4}]


def solve(p=5):
    # a < a⁴ < a³ is impossible: a⁴ < a³ needs 0 < a < 1, and there a⁴ < a
    return '−1 < a < 0' if p % 2 else 'ไม่มี'


def check(p=5):
    net = [k / 16 for k in range(-64, 65)]
    good = [a for a in net if a < a ** p < a ** (p - 1)]
    options = {'−1 < a < 0': [a for a in net if -1 < a < 0], '0 < a < 1': [a for a in net if 0 < a < 1], 'a < 1': [a for a in net if a < 1],
               'a > 1': [a for a in net if a > 1]}
    return ', '.join(k for k, v in options.items() if v == good) or 'ไม่มี'
