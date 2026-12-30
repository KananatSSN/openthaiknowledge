"""ข้อ 15 — Only the isosceles triangle with two equal angles is right; at 3 o'clock the hands make 90°. The answer is the option number.

``check`` tests the statements on all triangles with whole angles; o is the order of the options."""
PARAMS = {'o': ('obtuse', 'acute', 'equilateral', 'isosceles', 'clock')}
ANSWER = 4
VARIANTS = [{'o': ('isosceles', 'acute', 'equilateral', 'obtuse', 'clock')}]


def solve(o=('obtuse', 'acute', 'equilateral', 'isosceles', 'clock')):
    true = {'obtuse': False, 'acute': False, 'equilateral': False, 'isosceles': True, 'clock': 30 * 3 < 90}
    return [true[x] for x in o].index(True) + 1


def check(o=('obtuse', 'acute', 'equilateral', 'isosceles', 'clock')):
    triangles = [(a, b, 180 - a - b) for a in range(1, 179) for b in range(1, 180 - a)]
    two = [t for t in triangles if len(set(t)) < 3]
    right = []
    for k, x in enumerate(o, 1):
        if x == 'obtuse':
            ok = all(90 < v < 180 for v in range(1, 90))
        elif x == 'acute':
            ok = all(max(t) < 90 for t in triangles if min(t) < 90)
        elif x == 'equilateral':
            ok = all(len(set(t)) == 1 for t in two)
        elif x == 'isosceles':
            ok = all(sorted(t)[1] in (min(t), max(t)) for t in two)
        else:
            ok = 0 < 360 * 3 // 12 < 90
        if ok:
            right.append(k)
    return right[0] if len(right) == 1 else None

