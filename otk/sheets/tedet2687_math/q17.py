"""ข้อ 17 — The blocks of 3 change places from one block to the next. The answer is the option number.

``check`` continues the rows with period 6; o lists the options."""
PARAMS = {'o': ('SHH CHH SSS', 'SSS HHH CCC', 'SSS HHC HSS', 'HSS CHC HSS', 'HSS SHC HHC')}
ANSWER = 4
VARIANTS = [{'o': ('SHH CHH SSS', 'HSS CHC HSS', 'SSS HHC HSS', 'SSS HHH CCC', 'HSS SHC HHC')}]


def solve(o=('SHH CHH SSS', 'SSS HHH CCC', 'SSS HHC HSS', 'HSS CHC HSS', 'HSS SHC HHC')):
    rows = ('CHCHSSCHC', 'HSSCHCHSS')         # the two uncovered rows of the pattern, taken in turn
    hidden = ' '.join(rows[k % 2][3:6] for k in range(3))
    return o.index(hidden) + 1


def check(o=('SHH CHH SSS', 'SSS HHH CCC', 'SSS HHC HSS', 'HSS CHC HSS', 'HSS SHC HHC')):
    seen = {(4, k): x for k, x in enumerate('HSSCHCHSS')}
    seen.update({(5, k): x for k, x in enumerate('CHCHSSCHC')})
    fit = [k for k, x in enumerate(o, 1) if all(x.split()[i][j] == seen[5 - i % 2, 3 + j] for i in range(3) for j in range(3))]
    return fit[0] if len(fit) == 1 else None

