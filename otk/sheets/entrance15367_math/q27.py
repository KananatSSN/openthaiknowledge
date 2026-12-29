"""ข้อ 27 — 118 powers leave i⁹ + i¹⁰ = −1 + i, and 2/(−1 + i) = −1 − i.

``check`` adds all the powers."""
PARAMS = {'last': 126}
ANSWER = '-1 - i'
VARIANTS = [{'last': 125}, {'last': 127}]


def _say(re, im):
    sign = '+' if im > 0 else '-'
    size = '' if abs(im) == 1 else f'{abs(im):g}'
    if not im:
        return f'{re:g}'
    return f'{re:g} {sign} {size}i' if re else f'{"-" if im < 0 else ""}{size}i'


def solve(last=126):
    left = {1: (0, 1), 2: (-1, 1), 3: (-1, 0)}[(last - 8) % 4]      # what the powers left over add to
    n = left[0] ** 2 + left[1] ** 2
    return _say(2 * left[0] / n, -2 * left[1] / n)


def check(last=126):
    total, p = 0, 1
    for k in range(1, last + 1):
        p *= 1j
        total += p if k >= 9 else 0
    v = 2 / total
    return _say(round(v.real, 9), round(v.imag, 9))
