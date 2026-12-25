"""ข้อ 25 — ค on 1 and ข on 5 put ฉจ on 2, 3; ค on 6 and ข on 2 put ฉจ on 3, 4. ก and ง fill the rest in 2 ways each: 4.

``between`` = 3 people sit between ข and ค. ``check`` lists all seatings."""
from itertools import permutations

PARAMS = {'between': 3}
ANSWER = 4
VARIANTS = [{'between': 4}, {'between': 2}, {'between': 0}]


def solve(between):
    count = 0
    for c, b in ((1, 2 + between), (6, 5 - between)):
        count += 2 * sum(not {j, j - 1} & {c, b} and abs(j - c) > 1 and abs(j - b) > 1 for j in range(2, 7))
    return count


def check(between):
    count = 0
    for r in permutations('กขคงจฉ'):
        a = {n: k for k, n in enumerate(r, 1)}
        count += (a['ค'] in (1, 6) and abs(a['จ'] - a['ค']) != 1 and abs(a['จ'] - a['ข']) != 1 and a['จ'] == a['ฉ'] + 1
                  and abs(a['ข'] - a['ค']) == between + 1)
    return count
