"""ข้อ 3 — 972³ − 972 = 971 · 972 · 973 = 918329076.

``check`` multiplies all triples up to 1000; first is the first number."""
PARAMS = {'first': 918329076}
ANSWER = (918329076,)
VARIANTS = [{'first': 970299 * 100}]


def solve(first=918329076):
    out = []
    for n in (first, 935440372, 949861108, 976190498, 991025972):
        m = round(n ** (1 / 3))
        if m ** 3 - m == n:
            out.append(n)
    return tuple(out) or 'ไม่มี'


def check(first=918329076):
    triples = {k * (k + 1) * (k + 2) for k in range(1, 1100)}
    return tuple(n for n in (first, 935440372, 949861108, 976190498, 991025972) if n in triples) or 'ไม่มี'
