"""ข้อ 2 — A and C are acute with A smaller, B is right and D obtuse. The answer is the option number.

``check`` compares neighbours in every option; a lists the angles as measured in the picture."""
PARAMS = {'a': (28, 90, 66, 109)}
ANSWER = 2
VARIANTS = [{'a': (66, 90, 28, 109)}]


def solve(a=(28, 90, 66, 109)):
    order = ''.join(sorted('ABCD', key=lambda x: a['ABCD'.index(x)]))
    return ('ABCD', 'ACBD', 'CABD', 'DBAC', 'DBCA').index(order) + 1


def check(a=(28, 90, 66, 109)):
    size = dict(zip('ABCD', a))
    for k, t in enumerate(('ABCD', 'ACBD', 'CABD', 'DBAC', 'DBCA'), 1):
        if all(size[x] < size[y] for x, y in zip(t, t[1:])):
            return k

