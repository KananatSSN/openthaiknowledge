"""ข้อ 4 — The circle is around the square and around the triangle. The answer is the option number.

``check`` compares what each shape holds; o lists the shapes from the outside to the inside, + for shapes that cross (C circle, S square, T triangle)."""
PARAMS = {'o': ('SCT', 'TCS', 'TSC', 'CS+T', 'CST')}
ANSWER = 5
VARIANTS = [{'o': ('SCT', 'CST', 'TSC', 'CS+T', 'TCS')}]


def solve(o=('SCT', 'TCS', 'TSC', 'CS+T', 'CST')):
    fit = [k for k, w in enumerate(o, 1) if '+' not in w and w.index('C') < w.index('S') and w.index('C') < w.index('T')]
    return fit[0] if len(fit) == 1 else None


def check(o=('SCT', 'TCS', 'TSC', 'CS+T', 'CST')):
    holds = [{(a, b) for i, a in enumerate(w) for b in w[i + 1:]} if '+' not in w else set() for w in o]
    return [{('C', 'S'), ('C', 'T')} <= h for h in holds].index(True) + 1

