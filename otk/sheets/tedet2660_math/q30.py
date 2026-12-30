"""ข้อ 30 — Black ground, white line, and the first line goes to the right. The answer is the option number.

``check`` draws the picture for every option; o lists the options."""
PARAMS = {'o': ((0, 0, 'DA'), (1, 0, 'AD'), (0, 1, 'DA'), (1, 0, 'DA'), (1, 1, 'AD'))}
ANSWER = 4
VARIANTS = [{'o': ((0, 0, 'DA'), (1, 0, 'DA'), (0, 1, 'DA'), (1, 0, 'AD'), (1, 1, 'AD'))}]


def solve(o=((0, 0, 'DA'), (1, 0, 'AD'), (0, 1, 'DA'), (1, 0, 'DA'), (1, 1, 'AD'))):
    return o.index((1, 0, 'DA')) + 1


def check(o=((0, 0, 'DA'), (1, 0, 'AD'), (0, 1, 'DA'), (1, 0, 'DA'), (1, 1, 'AD'))):
    def square(corner):
        stops = ['AA', corner, 'DD', 'AD', 'AA']
        return {frozenset(s) for s in zip(stops, stops[1:])} == {frozenset(s) for s in (('AA', 'DA'), ('DA', 'DD'), ('DD', 'AD'), ('AD', 'AA'))}
    fit = [k for k, (ground, line, corner) in enumerate(o, 1) if ground > line and square(corner)]
    return fit[0] if len(fit) == 1 else None
