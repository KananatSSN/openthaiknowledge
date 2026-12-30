"""ข้อ 10 — 170 − 148 in 2563.

``check`` goes year by year; a and b list the values."""
PARAMS = {'a': (160, 166, 148, 154, 164), 'b': (144, 150, 170, 164, 150)}
ANSWER = 22
VARIANTS = [{'a': (160, 166, 148, 154, 164), 'b': (144, 150, 160, 164, 150)}]


def solve(a=(160, 166, 148, 154, 164), b=(144, 150, 170, 164, 150)):
    return max(abs(x - y) for x, y in zip(a, b))


def check(a=(160, 166, 148, 154, 164), b=(144, 150, 170, 164, 150)):
    most = 0
    for k in range(5):
        low, high = sorted((a[k], b[k]))
        most = max(most, high - low)
    return most

