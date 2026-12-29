"""ข้อ 27 — 890 is far from the rest, so the median suits: (60 + 70)/2 = 65.

``check`` tests the value and the measure of each option."""
PARAMS = {'top': 890}
ANSWER = 5
VARIANTS = [{'top': 80}]                        # no outlier: the mean, 65
OPTIONS = (('mode', 65), ('mean', 200), ('mean', 65), ('median', 200), ('median', 65))


def solve(top=890):
    d = sorted([40, 50, 60, 70, 90, top])
    return OPTIONS.index(('median', (d[2] + d[3]) / 2) if top > 200 else ('mean', sum(d) / 6)) + 1


def check(top=890):
    d = sorted([40, 50, 60, 70, 90, top])
    far = d[-1] - d[-2] > d[-2] - d[0]          # the last gap is wider than all the rest
    for i, (kind, value) in enumerate(OPTIONS, 1):
        if kind == ('median' if far else 'mean'):
            if (d[2] + d[3] if far else sum(d) / 3) == 2 * value:
                return i
