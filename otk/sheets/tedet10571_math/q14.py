"""ข้อ 14 — (a − b − c)(a² − b² − c²) = 0, and a < b + c. The answer is the option number.

``check`` searches whole-numbered triangles; order lists the statements."""
PARAMS = {'order': ('eq', 'ab', 'bc', 'ra', 'rc')}
ANSWER = 4
VARIANTS = [{'order': ('eq', 'ra', 'bc', 'ab', 'rc')}]


def solve(order=('eq', 'ab', 'bc', 'ra', 'rc')):
    return order.index('ra') + 1


def check(order=('eq', 'ab', 'bc', 'ra', 'rc')):
    T = [(a, b, c) for a in range(1, 45) for b in range(1, 45) for c in range(1, 45) if abs(b - c) < a < b + c and a ** 3 == (b + c) * a * a + (b * b + c * c) * a - (b * b + c * c) * (b + c)]
    test = {'eq': lambda a, b, c: a == b == c, 'ab': lambda a, b, c: a == b, 'bc': lambda a, b, c: b == c, 'ra': lambda a, b, c: a * a == b * b + c * c, 'rc': lambda a, b, c: c * c == a * a + b * b}
    ok = [k for k, s in enumerate(order, 1) if T and all(test[s](*t) for t in T)]
    return ok[0] if len(ok) == 1 else None

