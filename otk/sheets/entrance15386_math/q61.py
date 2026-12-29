"""ข้อ 61 — v = 8t³ + 8 and s = 2t⁴ + 8t − 2.

``check`` moves on from t = 1 in small steps."""
PARAMS = {'v1': 16, 's1': 8}
ANSWER = 46
TOL = 1e-6
VARIANTS = [{'v1': 10}, {'s1': 0}]


def solve(v1=16, s1=8):
    c = v1 - 8
    return 32 + 2 * c + s1 - 2 - c


def check(v1=16, s1=8):
    n = 2000
    h, t, v, s = 1 / n, 1.0, float(v1), float(s1)
    for _ in range(n):
        # over one step the speed gains the area under 24t²
        mid = v + 8 * ((t + h / 2) ** 3 - t ** 3)
        end = v + 8 * ((t + h) ** 3 - t ** 3)
        s += h / 6 * (v + 4 * mid + end)
        t, v = t + h, end
    return s
