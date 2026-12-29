"""ข้อ 52 — adding a moves the mean but not the spread, so 2 is false.

``check`` measures two sets of data."""
PARAMS = {'a': 7}
ANSWER = '2'
VARIANTS = [{'a': -7}]


def solve(a=7):
    return '2' if a > 0 else '1, 2'


def check(a=7):
    x = [1, 2, 4, 7, 8, 12, 13, 17, 20, 26]
    y = [v + a for v in x]

    def measure(d):
        m = sum(d) / 10
        s = (sum((v - m) ** 2 for v in d) / 10) ** 0.5
        return m, s, sum(abs(v - m) for v in d) / 10, (d[2] - m) / s
    p, q = measure(x), measure(y)
    truth = (p[0] < q[0], p[1] < q[1] - 1e-9, abs(p[2] - q[2]) < 1e-9, abs(p[3] - q[3]) < 1e-9)
    return ', '.join(str(i) for i, t in enumerate(truth, 1) if not t)
