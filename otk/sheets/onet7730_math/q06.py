"""ข้อ 6 — The rate is highest for 0–4 years; 2858.70 − 2541.15 = 317.55, not 307.55; 413.18 − 340.08 = 73.10 is right; and 65+ lies below 15–24. The answer is the number of the only true statement.

``check`` compares in hundredths; young is the rate for 5–14 years."""
PARAMS = {'young': 2541.15}
ANSWER = 6.3
VARIANTS = [{'young': 2551.15}]


def solve(young=2541.15):
    ok = (False, abs(2858.70 - young - 307.55) < 1e-6, True, False)
    good = [round(6 + k / 10, 1) for k, v in enumerate(ok, 1) if v]
    return good[0] if len(good) == 1 else tuple(good)


def check(young=2541.15):
    r = [285870, round(100 * young), 68142, 64811, 62307, 41318, 34950, 34008]
    good = []
    if r.index(max(r)) == 7:
        good.append(6.1)
    if r[0] - r[1] == 30755:
        good.append(6.2)
    if r[5] - r[7] == 7310:
        good.append(6.3)
    if r[7] - r[2] == 34124:
        good.append(6.4)
    return good[0] if len(good) == 1 else tuple(good)

