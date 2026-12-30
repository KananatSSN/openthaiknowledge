"""ข้อ 4 — Without the marbles the water stands at 4, 3 and 5 marks. The answer is the option number.

``check`` takes the marbles out one by one; w lists the marks and s the marbles of A, B and C."""
PARAMS = {'w': (6, 4, 5), 's': (2, 1, 0), 'o': ('ABC', 'ACB', 'BAC', 'CAB', 'CBA')}
ANSWER = 4
VARIANTS = [{'w': (6, 5, 3), 's': (2, 0, 0), 'o': ('ABC', 'ACB', 'BAC', 'CAB', 'CBA')}]


def solve(w=(6, 4, 5), s=(2, 1, 0), o=('ABC', 'ACB', 'BAC', 'CAB', 'CBA')):
    water = {g: a - b for g, a, b in zip('ABC', w, s)}
    return o.index(''.join(sorted('ABC', key=lambda g: -water[g]))) + 1


def check(w=(6, 4, 5), s=(2, 1, 0), o=('ABC', 'ACB', 'BAC', 'CAB', 'CBA')):
    level, left = list(w), list(s)
    while any(left):
        for i in range(3):
            if left[i]:
                left[i] -= 1
                level[i] -= 1
    return next(k for k, t in enumerate(o, 1) if level['ABC'.index(t[0])] > level['ABC'.index(t[1])] > level['ABC'.index(t[2])])

