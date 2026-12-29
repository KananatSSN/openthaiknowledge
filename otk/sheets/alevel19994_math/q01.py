"""ข้อ 1 — 12 people like something, so 9 + 11 − 12 = 8 like both and 1 likes documentaries only.

``check`` tries every overlap."""

PARAMS = {'total': 15, 'doc': 9, 'drama': 11, 'none': 3}
ANSWER = 1
VARIANTS = [{'none': 1}, {'doc': 8, 'none': 2}, {'drama': 7}]


def solve(total=15, doc=9, drama=11, none=3):
    return total - none - drama


def check(total=15, doc=9, drama=11, none=3):
    both, = [b for b in range(min(doc, drama) + 1) if doc + drama - b + none == total]
    return doc - both
