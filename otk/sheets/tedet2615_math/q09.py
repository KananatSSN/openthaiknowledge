"""ข้อ 9 — The third card takes the kinds that are left: 1, 1, 3, 1. The answer is the option number.

``check`` tests every option for repeated kinds; c lists shape, eyes, mouth and horn of the two cards."""
PARAMS = {'c': ((2, 2, 2, 2), (3, 3, 1, 3)), 'o': ((1, 1, 3, 2), (1, 1, 2, 2), (1, 1, 3, 1), (1, 3, 3, 1), (1, 1, 1, 1))}
ANSWER = 3
VARIANTS = [{'c': ((2, 2, 2, 1), (3, 3, 1, 3)), 'o': ((1, 1, 3, 2), (1, 1, 2, 2), (1, 1, 3, 1), (1, 3, 3, 1), (1, 1, 1, 1))}]


def solve(c=((2, 2, 2, 2), (3, 3, 1, 3)), o=((1, 1, 3, 2), (1, 1, 2, 2), (1, 1, 3, 1), (1, 3, 3, 1), (1, 1, 1, 1))):
    return o.index(tuple(6 - a - b for a, b in zip(*c))) + 1


def check(c=((2, 2, 2, 2), (3, 3, 1, 3)), o=((1, 1, 3, 2), (1, 1, 2, 2), (1, 1, 3, 1), (1, 3, 3, 1), (1, 1, 1, 1))):
    fit = [k for k, card in enumerate(o, 1) if all(len(set(kinds)) == 3 for kinds in zip(*c, card))]
    return fit[0] if len(fit) == 1 else None

