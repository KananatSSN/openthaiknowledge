"""ข้อ 1 — |x − 2555| is 2555 or 1469, so x = 0, 1086, 4024, 5110: 0 is not positive, the sum is 10220 and the distance 5110: none holds.

``check`` tests every whole number; c is the 543."""
PARAMS = {'c': 543}
ANSWER = 'ไม่มี'
VARIANTS = [{'c': 400}]


def solve(c=543):
    x = [2555 + s * (2012 + t * c) for s in (1, -1) for t in (1, -1)]
    return ', '.join(k for k, ok in zip('กขค', (min(x) > 0, sum(x) < 10000, 2 * (2012 + c) < 5000)) if ok) or 'ไม่มี'


def check(c=543):
    x = [n for n in range(-9000, 9001) if abs(abs(n - 2555) - 2012) == c]
    good = (len(x) == 4 and all(v > 0 for v in x), sum(x) < 10000, x[-1] - x[0] < 5000)
    return ', '.join(k for k, ok in zip('กขค', good) if ok) or 'ไม่มี'
