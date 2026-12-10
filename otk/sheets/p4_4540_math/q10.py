"""ข้อ 10 — บางคัน leaves at 19.25 and arrives at 09.15 the next morning: 13 h 50 min (option 3).

An arrival earlier in the day than the departure is read as the next day, as the key does. The answer is (hours, minutes). ``check`` runs the clock forward minute by minute."""

PARAMS = {'dep': (19, 25), 'arr': (9, 15)}
ANSWER = (13, 50)
VARIANTS = [{'arr': (8, 35)}, {'dep': (18, 35)}, {'dep': (9, 30), 'arr': (23, 40)}]


def solve(dep=(19, 25), arr=(9, 15)):
    t = (arr[0] * 60 + arr[1]) - (dep[0] * 60 + dep[1])
    return divmod(t % (24 * 60), 60)


def check(dep=(19, 25), arr=(9, 15)):
    h, m, k = dep[0], dep[1], 0
    while (h, m) != arr:
        m += 1
        if m == 60:
            h, m = (h + 1) % 24, 0
        k += 1
    return (k // 60, k % 60)
