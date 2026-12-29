"""ข้อ 41 — The areas must follow the frequencies: the class of double width gets the height 12.5, and the first starts at 999.5.

``check`` compares the area of each bar with its frequency."""
PARAMS = {'low': 1000}                          # the lowest salary, or 0 when it is not known
ANSWER = '4'
VARIANTS = [{'low': 0}]
_O = ((0, (5, 10, 25, 10)), (0, (2.5, 10, 12.5, 10)), (999.5, (5, 10, 25, 10)), (999.5, (5, 10, 12.5, 10)))


def solve(low=1000):
    return '4' if low else '2'


def check(low=1000):
    ok = []
    for i, (start, h) in enumerate(_O, 1):
        ends = (start, 1999.5, 2999.5, 4999.5, 5999.5)
        area = [y * round((b - a) / 1000) for y, a, b in zip(h, ends, ends[1:])]
        if start == max(low - 0.5, 0) and area == [5, 10, 25, 10]:
            ok.append(str(i))
    return ', '.join(ok)
