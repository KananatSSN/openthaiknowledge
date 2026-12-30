"""ข้อ 19 — 2 = 0010 and 5 = 0101 in base two, so there are 1 + 3 · 2 = 7 ones.

``check`` divides by 2; text is the number in base sixteen."""
PARAMS = {'text': '2555'}
ANSWER = 7
VARIANTS = [{'text': '2012'}]


def solve(text='2555'):
    ones = (0, 1, 1, 2, 1, 2, 2, 3, 1, 2)
    return sum(ones[int(c)] for c in text)


def check(text='2555'):
    n, count = 0, 0
    for c in text:
        n = 16 * n + int(c)
    while n:
        n, d = divmod(n, 2)
        count += d
    return count

