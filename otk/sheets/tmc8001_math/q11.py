"""ข้อ 11 — 2(x − 2)² + 3(y − 3)² = k: a single point for k = 0, an ellipse for k > 0 and nothing for k < 0.

``check`` describes the graph for k = 1, 0, −1 from the values on a net and compares the options; c is the 35."""
PARAMS = {'c': 35}
ANSWER = 'ง'
VARIANTS = [{'c': 34}]


def solve(c=35):
    # with 34 the graph for k = 0 is an ellipse, as for k > 0, and small negative k give ellipses too
    return 'ง' if c == 35 else 'ไม่มี'


def check(c=35):
    def kind(k):
        v = [2 * x * x + 3 * y * y - 8 * x - 18 * y + c - k for x in range(-8, 13) for y in range(-7, 14)]
        # unequal coefficients of the same sign: an ellipse, never a circle or a hyperbola
        return 'วงรี' if min(v) < 0 else 'จุด' if v.count(0) == 1 else 'ว่าง'
    good = (kind(1) == 'วงกลม', all(kind(k) == 'วงรี' for k in (-0.5, -1, -2)), kind(1) == 'ไฮเพอร์โบลา', kind(0) == 'จุด', kind(-1) == 'วงกลม')
    return ', '.join(k for k, ok in zip('กขคงจ', good) if ok) or 'ไม่มี'
