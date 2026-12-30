"""ข้อ 16 — In 2567, 2980 − 2495.

``check`` compares year by year; p lists production and export."""
PARAMS = {'p': ((2980, 2495), (2600, 2272), (2445, 2015), (2310, 1933), (2105, 1674))}
ANSWER = 485
VARIANTS = [{'p': ((2980, 2595), (2600, 2272), (2445, 2015), (2310, 1933), (2105, 1674))}]


def solve(p=((2980, 2495), (2600, 2272), (2445, 2015), (2310, 1933), (2105, 1674))):
    return max(a - b for a, b in p)


def check(p=((2980, 2495), (2600, 2272), (2445, 2015), (2310, 1933), (2105, 1674))):
    best = 0
    for a, b in p:
        if b + best < a:
            best = a - b
    return best

