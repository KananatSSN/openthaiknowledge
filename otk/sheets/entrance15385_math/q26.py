"""ข้อ 26 — term 3 over term 2 is (n − 1)/x = 2.

``check`` looks for n and x that give both terms."""
PARAMS = {'t': (160, 320)}
ANSWER = '2'
VARIANTS = [{'t': (216, 216)}]


def solve(t=(160, 320)):
    r = t[1] / t[0]                             # n − 1 = rx
    return {2: '2', 1: 'ไม่มี'}[r]


def check(t=(160, 320)):
    good = [(x, n) for x in range(1, 50) for n in range(2, 30)
            if 2 * n * x ** (n - 1) == t[0] and 2 * n * (n - 1) * x ** (n - 2) == t[1]]
    assert good
    return ', '.join(str(i) for i, ok in enumerate((all(x == n - 2 for x, n in good), all(2 * x == n - 1 for x, n in good),
                                                    all(2 * x == n + 1 for x, n in good), all(3 * x == n - 2 for x, n in good)), 1) if ok) or 'ไม่มี'
