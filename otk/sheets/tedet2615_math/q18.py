"""ข้อ 18 — 750 + 1,250 + 1,300 + 1,500 = 4,800 g. The answer is the option number.

``check`` adds fruit by fruit; m is the mango's 650 g and o lists the options in grams."""
PARAMS = {'m': 650, 'o': (48050, 4800, 4080, 3850, 3800)}
ANSWER = 2
VARIANTS = [{'m': 290, 'o': (48050, 4800, 4080, 3850, 3800)}]


def solve(m=650, o=(48050, 4800, 4080, 3850, 3800)):
    return o.index(750 + 5 * 250 + 2 * m + 1500) + 1


def check(m=650, o=(48050, 4800, 4080, 3850, 3800)):
    box = [750] + [250] * 5 + [m] * 2 + [1500]
    for w in box[1:]:
        box[0] += w
    return [w == box[0] for w in o].index(True) + 1

