"""ข้อ 22 — 255, 315, 375, 435.

``check`` tries all first codes; s is the step 60."""
PARAMS = {'s': 60}
ANSWER = 9
VARIANTS = [{'s': 50}]


def solve(s=60):
    found = [(v // 100, (v + 3 * s) // 100, (v + 3 * s) // 10 % 10) for v in range(105, 1000, 10) if (v + s) // 100 == 3 and (v + 2 * s) // 10 % 10 == 7]
    return sum(found[0]) if len(found) == 1 else None


def check(s=60):
    found = set()
    for last in range(100, 1000):
        codes = [last - k * s for k in (3, 2, 1, 0)]
        if codes[0] >= 100 and str(codes[0])[2] == '5' and str(codes[1])[0] == '3' and str(codes[2])[1] == '7' and str(last)[2] == '5':
            found.add(int(str(codes[0])[0]) + int(str(last)[0]) + int(str(last)[1]))
    return found.pop() if len(found) == 1 else None

