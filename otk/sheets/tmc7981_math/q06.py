"""ข้อ 6 — f, g and g⁻¹ are functions; f⁻¹ takes 2 to i and to m: three functions.

``check`` applies the definition; last is the second element of the pair (c, 0)."""
PARAMS = {'last': 0, 'first': 2}
ANSWER = 3
VARIANTS = [{'last': 5, 'first': 7}]


def solve(last=0, first=2):
    return 3 + (len({first, 0, 2, last}) == 4)


def check(last=0, first=2):
    f, g = [('i', first), ('t', 0), ('m', 2), ('c', last)], [(2, 'i'), (5, 't'), (6, 'm'), (3, 'c')]

    def function(r):
        return all(y == z for x, y in r for w, z in r if x == w)
    return sum(function(r) for r in (f, [(y, x) for x, y in f], g, [(y, x) for x, y in g]))
