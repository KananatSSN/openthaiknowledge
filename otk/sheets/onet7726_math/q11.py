"""ข้อ 11 — Only equilateral triangles always have the same angles. The answer is the option number.

``check`` looks for two triangles of the kind with different angles; kinds are the options."""
PARAMS = {'kinds': ('right', 'isosceles', 'obtuse', 'equilateral')}
ANSWER = 4
VARIANTS = [{'kinds': ('right', 'equilateral', 'obtuse', 'isosceles')}]


def solve(kinds=('right', 'isosceles', 'obtuse', 'equilateral')):
    return kinds.index('equilateral') + 1


def check(kinds=('right', 'isosceles', 'obtuse', 'equilateral')):
    a = [(x, y, 180 - x - y) for x in range(10, 180, 10) for y in range(x, 180, 10) if 180 - x - y >= y]
    sets = {'right': {t for t in a if t[2] == 90}, 'isosceles': {t for t in a if len(set(t)) < 3},
            'obtuse': {t for t in a if t[2] > 90}, 'equilateral': {t for t in a if len(set(t)) == 1}}
    return next(k for k, name in enumerate(kinds, 1) if len(sets[name]) == 1)

