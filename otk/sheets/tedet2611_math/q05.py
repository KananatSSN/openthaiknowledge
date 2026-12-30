"""ข้อ 5 — The orange juice stands high and the grape juice about half as high. The answer is the option number.

``check`` compares the shares; the heights are measured in the picture, o lists both heights in the options."""
PARAMS = {'o': ((44, 27), (44, 44), (38, 56), (38, 44), (48, 8))}
ANSWER = 1
VARIANTS = [{'o': ((48, 8), (44, 44), (38, 56), (38, 44), (44, 27))}]


def solve(o=((44, 27), (44, 44), (38, 56), (38, 44), (48, 8))):
    # in the bottles the orange juice fills 225 + part of the neck, the grape juice 140 of the wide part
    share = 140 / (225 + 30)
    return min(range(1, 6), key=lambda k: abs(o[k - 1][1] / o[k - 1][0] - share))


def check(o=((44, 27), (44, 44), (38, 56), (38, 44), (48, 8))):
    fit = [k for k, (a, b) in enumerate(o, 1) if a > b and 3 * b > a]
    return fit[0] if len(fit) == 1 else None

