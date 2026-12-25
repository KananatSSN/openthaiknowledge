"""ข้อ 16 — radio listeners: 48 who follow social media and 120 who do not; 48/168 = 28.57%.

``social`` of 1000 follow social media; ``p`` and ``q`` are the 12% and 20%. ``check`` uses chances for one person."""
PARAMS = {'social': 400, 'p': 12, 'q': 20}
ANSWER = 28.57
TOL = 1e-9
VARIANTS = [{'social': 500}, {'p': 30}, {'social': 250, 'q': 8}]


def solve(social, p, q):
    both, radio = social * p, (1000 - social) * q
    return round(100 * both / (both + radio), 2)


def check(social, p, q):
    s = social / 1000
    ratio = (1 - s) / s * (q / p)                         # the odds against
    return round(100 / (1 + ratio), 2)
