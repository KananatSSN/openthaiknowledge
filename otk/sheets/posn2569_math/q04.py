"""ข้อ 4 — with t = √(x − 7) and y = √(x + 3 − at), the equation says x − at = −2y, so y² + 2y − 3 = 0, y = 1 and t² − at + 9 = 0;
two distinct roots t ≥ 0 need a² > 36, so a = 7.

Generalised to x + 2√(x + q − a√(x − p)) − a√(x − p) = 0. ``check`` scans x for sign changes of the left side for a = 1, 2, …."""

PARAMS = {'p': 7, 'q': 3}
ANSWER = 7
VARIANTS = [{'q': 8}, {'p': 2}, {'p': 12, 'q': 15}]


def solve(p=7, q=3):
    import math
    y = -1 + math.sqrt(1 + q)
    c = p + 2 * y
    a = 1
    while a * a <= 4 * c + 1e-12:
        a += 1
    return a


def check(p=7, q=3):
    import math
    def roots(a):
        def F(x):
            t = math.sqrt(x - p)
            w = x + q - a * t
            return None if w < 0 else x + 2 * math.sqrt(w) - a * t
        cnt, last = 0, None
        N = 200000
        for i in range(N + 1):
            f = F(p + 400.0 * i / N)
            if f is None:
                last = None
                continue
            sg = (f > 1e-15) - (f < -1e-15)
            if sg == 0:
                cnt += 1
            elif last not in (None, 0) and sg != last:
                cnt += 1
            last = sg
        return cnt
    a = 1
    while roots(a) < 2:
        a += 1
    return a
