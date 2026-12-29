"""ข้อ 30 — Mean 20 < median 25 < mode 30: the low values pull the mean down, so the tail is on the left.

``check`` looks at which side of the mode the mean and the median fall."""
PARAMS = {'mean': 20, 'median': 25, 'mode': 30}
ANSWER = 'เบ้ทางซ้าย'
VARIANTS = [{'mean': 30, 'mode': 20}, {'mean': 25, 'mode': 25}]


def solve(mean=20, median=25, mode=30):
    if mean < median < mode:
        return 'เบ้ทางซ้าย'
    if mode < median < mean:
        return 'เบ้ทางขวา'
    return 'สมมาตร' if mean == median == mode else 'สรุปไม่ได้'


def check(mean=20, median=25, mode=30):
    side = [(v > mode) - (v < mode) for v in (mean, median)]
    if side == [0, 0]:
        return 'สมมาตร'
    if side[0] == side[1] and abs(mean - mode) > abs(median - mode):
        return 'เบ้ทางขวา' if side[0] > 0 else 'เบ้ทางซ้าย'
    return 'สรุปไม่ได้'
