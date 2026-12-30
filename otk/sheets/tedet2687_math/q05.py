"""ข้อ 5 — Only 560 ÷ 70 = 8 differs, and start 3 leads there.

``check`` follows all five starts at the same time; s lists the rungs from top to bottom by their left line."""
PARAMS = {'s': (2, 4, 3, 1, 4, 1, 2, 1, 3)}
ANSWER = 3
VARIANTS = [{'s': (2, 4, 3, 1, 4, 1, 2, 1)}]


def solve(s=(2, 4, 3, 1, 4, 1, 2, 1, 3)):
    end = (420 // 60, 630 // 90, 350 // 50, 560 // 70, 140 // 20)
    result = []
    for start in range(1, 6):
        line = start
        for rung in s:
            if line == rung:
                line += 1
            elif line == rung + 1:
                line -= 1
        result.append(end[line - 1])
    return next(k for k, v in enumerate(result, 1) if result.count(v) == 1)


def check(s=(2, 4, 3, 1, 4, 1, 2, 1, 3)):
    order = [1, 2, 3, 4, 5]
    for rung in s:
        order[rung - 1], order[rung] = order[rung], order[rung - 1]
    return order[3]

