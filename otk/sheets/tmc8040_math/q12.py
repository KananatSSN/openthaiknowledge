"""ข้อ 12 — The data are 125, 125, 130, x, y with x + y = 264 and x, y different and above 130: 131 and 133. The range is 8.

``check`` lists all possible data; total is the sum 5 · 128.8 = 644."""
PARAMS = {'total': 644}
ANSWER = 8
VARIANTS = [{'total': 645}]


def solve(total=644):
    rest = total - 380
    pairs = [(x, rest - x) for x in range(131, rest) if x < rest - x]
    return pairs[0][1] - 125 if len(pairs) == 1 else 'ข้อมูลไม่เพียงพอ'


def check(total=644):
    ranges = set()
    for a in range(100, 126):
        for b in range(a, 131):
            for d in range(130, 160):
                e = total - a - b - 130 - d
                if e >= d:
                    data = [a, b, 130, d, e]
                    if data.count(125) > max(data.count(v) for v in data if v != 125):
                        ranges.add(e - a)
    return ranges.pop() if len(ranges) == 1 else 'ข้อมูลไม่เพียงพอ'
