"""ข้อ 27 — The shaded part is (n − 2)/2 circles, so the rest is 2 circles more. The answer is the option number.

``check`` computes for polygons of several shapes; order lists the statements."""
PARAMS = {'order': ('more', 'less', 'shape', 'same', 'round')}
ANSWER = 4
VARIANTS = [{'order': ('same', 'less', 'shape', 'more', 'round')}]


def solve(order=('more', 'less', 'shape', 'same', 'round')):
    return order.index('same') + 1


def check(order=('more', 'less', 'shape', 'same', 'round')):
    def parts(n, bend):
        a = [(n - 2) * 180 / n] * n              # angles, bent in pairs
        a[0] += bend
        a[1] -= bend
        return sum(a) / 360, sum(a) / 360 * 2 + n * 2    # area in circles; arcs and radii
    diff = [round(n - 2 * parts(n, 0)[0], 9) for n in range(4, 12)]
    truth = {'more': all(x < y for x, y in zip(diff, diff[1:])), 'less': all(x > y for x, y in zip(diff, diff[1:])),
             'same': len(set(diff)) == 1, 'shape': abs(parts(6, 0)[0] - parts(6, 20)[0]) > 1e-9, 'round': abs(parts(6, 0)[1] - parts(6, 20)[1]) > 1e-9}
    ok = [k for k, s in enumerate(order, 1) if truth[s]]
    return ok[0] if len(ok) == 1 else None

