"""ข้อ 19 — Brand A sold 260 in the central region against 110 and 180, so option 4 is right; the others misread the bars.

``sold`` holds (north, central, south) for A, B, C. The answer lists the correct options.
``check`` ranks the bars."""

PARAMS = {'sold': ((110, 260, 180), (80, 230, 290), (150, 210, 170))}
ANSWER = '4'
VARIANTS = [{'sold': ((160, 260, 180), (80, 230, 290), (150, 210, 170))},
            {'sold': ((110, 170, 180), (80, 230, 290), (150, 210, 170))},
            {'sold': ((110, 260, 180), (80, 200, 190), (150, 210, 270))}]


def solve(sold=((110, 260, 180), (80, 230, 290), (150, 210, 170))):
    a, b, c = sold
    true = (a[0] > max(b[0], c[0]), sum(a) < min(sum(b), sum(c)), c[2] > c[1] and a[2] <= a[1] and b[2] <= b[1],
            a[1] > max(a[0], a[2]), c[1] > b[1])
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)


def check(sold=((110, 260, 180), (80, 230, 290), (150, 210, 170))):
    of = dict(zip('ABC', sold))
    true = (sorted(of, key=lambda k: of[k][0])[-1] == 'A', sorted(of, key=lambda k: sum(of[k]))[0] == 'A',
            [k for k in of if of[k][2] > of[k][1]] == ['C'], of['A'].index(max(of['A'])) == 1,
            of['C'][1] - of['B'][1] > 0)
    return ', '.join(str(i) for i, t in enumerate(true, 1) if t)
