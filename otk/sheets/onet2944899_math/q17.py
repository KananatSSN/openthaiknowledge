"""ข้อ 17 — The sums are 268, 270, 270 and 272, so science has the greatest mean. The answer is the option number.

``check`` compares the distances from 90; sci are the marks in science."""
PARAMS = {'sci': (92, 88, 92)}
ANSWER = 4
VARIANTS = [{'sci': (84, 88, 92)}]


def solve(sci=(92, 88, 92)):
    s = [84 + 90 + 94, 270, 94 + 88 + 88, sum(sci)]
    top = [k for k, v in enumerate(s, 1) if v == max(s)]
    return top[0] if len(top) == 1 else tuple(top)


def check(sci=(92, 88, 92)):
    d = [sum(v - 90 for v in t) / 3 for t in ((84, 90, 94), (90, 90, 90), (94, 88, 88), sci)]
    top = [k for k in range(1, 5) if all(d[k - 1] >= e for e in d)]
    return top[0] if len(top) == 1 else tuple(top)

