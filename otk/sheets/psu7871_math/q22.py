"""ข้อ 22 — u = v = w (any non-zero vector) solves the system, which breaks options 1, 2 and 3; u = −i, v = j, w = k also solves it
and has u·v + v·w + w·u = 0, which breaks option 4. So no option must hold (option 5).

The answer is the option that holds for every solution (5 when none does). ``opts`` are the options considered. ``solve`` tests the
two witness solutions; ``check`` finds every solution with entries in {−1, 0, 1}."""

PARAMS = {'opts': (1, 2, 3, 4)}
ANSWER = 5
VARIANTS = [{'opts': (1, 2)}, {'opts': (3, 4)}, {'opts': (4,)}]
NOTE = 'Option 3 is read as (u × v) × w.'


def solve(opts=(1, 2, 3, 4)):
    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    tests = {1: lambda u, v, w: u != v and v != w and u != w,
             2: lambda u, v, w: dot(u, v) != dot(v, w) and dot(v, w) != dot(w, u) and dot(u, v) != dot(w, u),
             3: lambda u, v, w: cross(cross(u, v), w) != (0, 0, 0),
             4: lambda u, v, w: dot(u, v) + dot(v, w) + dot(w, u) != 0}
    wit = [((2, 1, 0), (2, 1, 0), (2, 1, 0)), ((-1, 0, 0), (0, 1, 0), (0, 0, 1))]
    for u, v, w in wit:
        assert add(u, cross(v, w)) == add(v, cross(w, u)) == add(w, cross(u, v))
    good = [k for k in opts if all(tests[k](*s) for s in wit)]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5


def check(opts=(1, 2, 3, 4)):
    from itertools import product

    def cross(a, b):
        return (a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0])

    dot = lambda a, b: sum(x * y for x, y in zip(a, b))
    add = lambda a, b: tuple(x + y for x, y in zip(a, b))
    vecs = [v for v in product((-1, 0, 1), repeat=3) if any(v)]
    sols = [(u, v, w) for u in vecs for v in vecs for w in vecs
            if add(u, cross(v, w)) == add(v, cross(w, u)) == add(w, cross(u, v))]
    tests = {1: lambda u, v, w: u != v and v != w and u != w,
             2: lambda u, v, w: dot(u, v) != dot(v, w) and dot(v, w) != dot(w, u) and dot(u, v) != dot(w, u),
             3: lambda u, v, w: cross(cross(u, v), w) != (0, 0, 0),
             4: lambda u, v, w: dot(u, v) + dot(v, w) + dot(w, u) != 0}
    good = [k for k in opts if all(tests[k](*s) for s in sols)]
    return (good[0] if len(good) == 1 else tuple(good)) if good else 5
