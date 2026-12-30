"""ข้อ 5 — Shade, two right, shade, two down, shade, two left, shade. The answer is the option number.

``check`` follows the commands with one number for the place; o lists the commands, S for shade."""
PARAMS = {'o': ['SRSDSLSRRD', 'SRRSDDSLLS', 'RDSRDSRDSRDS', 'RSDDSLLSRRS', 'SDDSLSRRSDD']}
ANSWER = 2
VARIANTS = [{'o': ['SRRSDDSLLS', 'RDSRDSRDSRDS', 'RSDDSLLSRRS', 'SDDSLSRRSDD', 'SRSDSLSRRD']}]


def solve(o=['SRSDSLSRRD', 'SRRSDDSLLS', 'RDSRDSRDSRDS', 'RSDDSLLSRRS', 'SDDSLSRRSDD']):
    for k, w in enumerate(o, 1):
        x = y = 0
        dark = set()
        for c in w:
            if c == 'S':
                dark.add((x, y))
            x += (c == 'R') - (c == 'L')
            y += c == 'D'
        if dark == {(0, 0), (2, 0), (0, 2), (2, 2)}:
            return k


def check(o=['SRSDSLSRRD', 'SRRSDDSLLS', 'RDSRDSRDSRDS', 'RSDDSLLSRRS', 'SDDSLSRRSDD']):
    step = {'R': 1, 'L': -1, 'D': 10, 'S': 0}
    fits = []
    for k, w in enumerate(o, 1):
        places = [sum(step[c] for c in w[:i]) for i in range(len(w)) if w[i] == 'S']
        if sorted(set(places)) == [0, 2, 20, 22]:
            fits.append(k)
    assert len(fits) == 1
    return fits[0]

