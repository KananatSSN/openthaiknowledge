"""ข้อ 10 — Only the second figure has 3, 2 and 1 boxes in its layers. The answer is the option number.

``check`` counts the boxes above each height; o lists the piles."""
PARAMS = {'o': ((3, 1, 1), (3, 2, 1), (3, 1, 1), (3, 1, 1), (2, 1, 2))}
ANSWER = 2
VARIANTS = [{'o': ((3, 1, 1), (2, 1, 2), (3, 1, 1), (3, 2, 1), (3, 1, 1))}]


def solve(o=((3, 1, 1), (3, 2, 1), (3, 1, 1), (3, 1, 1), (2, 1, 2))):
    return [tuple(sum(h > z for h in p) for z in range(3)) for p in o].index((3, 2, 1)) + 1


def check(o=((3, 1, 1), (3, 2, 1), (3, 1, 1), (3, 1, 1), (2, 1, 2))):
    fit = []
    for k, p in enumerate(o, 1):
        boxes = [z for h in p for z in range(1, h + 1)]
        if sorted(boxes) == [1, 1, 1, 2, 2, 3]:
            fit.append(k)
    return fit[0] if len(fit) == 1 else None

