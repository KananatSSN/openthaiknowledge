"""ข้อ 11 — f(1) = f(−1) = 0 gives m = 2 and n = −3, so g(x) = mx² + nx + 1; put in m and n.

``check`` tries whole m and n and divides f by x² − 1 at the two points."""
PARAMS = {'c2': -1, 'c1': 3, 'c0': -1}
ANSWER = '3, 28'
VARIANTS = [{'c1': 5}, {'c2': 1, 'c0': -4}]


def solve(c2=-1, c1=3, c0=-1):
    m, n = -(c2 + c0), -c1
    return ', '.join(str(m * x * x + n * x - c0) for x in (m, n))


def check(c2=-1, c1=3, c0=-1):
    for m in range(-20, 21):
        for n in range(-20, 21):
            # x² ≡ 1: the remainder is (n + c1)x + (m + c2 + c0)
            def f(x):
                return m * x ** 4 + n * x ** 3 + c2 * x * x + c1 * x + c0
            if f(1) == 0 == f(-1):
                return ', '.join(str(f(x) // (x * x - 1)) for x in (m, n))
