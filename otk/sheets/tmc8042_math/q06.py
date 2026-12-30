"""ข้อ 6 — The partial sums repeat −i, −1 − i, −1, 0, so n leaves the remainder 3 on division by 4: 2555.

``check`` adds the powers up to each option; the sum is given by its two parts."""
PARAMS = {'re': -1, 'im': 0}
ANSWER = 2555
VARIANTS = [{'re': -1, 'im': -1}]


def solve(re=-1, im=0):
    r = {(0, -1): 1, (-1, -1): 2, (-1, 0): 3, (0, 0): 0}[re, im]
    return next(n for n in range(2552, 2557) if n % 4 == r)


def check(re=-1, im=0):
    found, a, b, x, y = [], 0, 0, 1, 0
    for n in range(1, 2557):
        x, y = y, -x                      # times −i
        a, b = a + x, b + y
        if n >= 2552 and (a, b) == (re, im):
            found.append(n)
    assert len(found) == 1
    return found[0]
