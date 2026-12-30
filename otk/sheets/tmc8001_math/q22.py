"""ข้อ 22 — The function falls to 1 at 2, rises to 4 at 5, falls to 3 at 6 and rises again: four solutions for 3 < k < 4, so 3.5.

``check`` counts the solutions for every option; last is the 6."""
PARAMS = {'last': 6}
ANSWER = 3.5
VARIANTS = [{'last': 7}]


def solve(last=6):
    # values at 5 and at the last corner
    high, low = 3 + last - 5, last - 2 - (last - 5)
    good = [k for k in (4.5, 4, 3.5, 3, 2.5) if low < k < high]
    return good[0] if len(good) == 1 else ', '.join(map(str, good))


def check(last=6):
    good = []
    for k in (4.5, 4, 3.5, 3, 2.5):
        v = [abs(j / 8 - 2) - abs(j / 8 - 5) + abs(j / 8 - last) - k for j in range(-160, 241)]
        if sum(a == 0 for a in v) + sum(a * b < 0 for a, b in zip(v, v[1:])) == 4:
            good.append(k)
    return good[0] if len(good) == 1 else ', '.join(map(str, good))
