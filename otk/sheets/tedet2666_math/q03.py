"""ข้อ 3 — 100 cm are a metre, not a kilometre. The answer is the option number.

``check`` compares the sizes of the units; o lists letter and unit."""
PARAMS = {'o': (('A', 'mm'), ('B', 'cm'), ('C', 's'), ('D', 'min'), ('E', 'km'))}
ANSWER = 5
VARIANTS = [{'o': (('A', 'mm'), ('E', 'km'), ('C', 's'), ('D', 'min'), ('B', 'cm'))}]


def solve(o=(('A', 'mm'), ('B', 'cm'), ('C', 's'), ('D', 'min'), ('E', 'km'))):
    true = {'A': 'mm', 'B': 'cm', 'C': 's', 'D': 'min', 'E': 'm'}
    wrong = [k for k, (x, u) in enumerate(o, 1) if true[x] != u]
    return wrong[0] if len(wrong) == 1 else None


def check(o=(('A', 'mm'), ('B', 'cm'), ('C', 's'), ('D', 'min'), ('E', 'km'))):
    size = {'mm': 1, 'cm': 10, 'km': 1000000, 's': 1, 'min': 60}
    v = {x: size[u] for x, u in o}
    assert v['A'] + 9 * v['A'] == v['B'] and 23 * v['C'] + 37 * v['C'] == v['D']
    return next(k for k, (x, _) in enumerate(o, 1) if x == 'E' and v['E'] != 100 * v['B'])

