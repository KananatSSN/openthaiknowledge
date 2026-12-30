"""ข้อ 25 — Every 120 seconds it happens twice, at 42 and at 90.

``check`` follows the hour second by second; r is the length of the common time."""
PARAMS = {'r': 2}
ANSWER = 60
VARIANTS = [{'r': 1}]


def solve(r=2):
    go = [t % 6 < 3 and t % 8 < 4 and t % 10 < 5 for t in range(120)]
    text = ''.join('x' if g else ' ' for g in go)
    assert text[-1] == ' '
    return text.split().count('x' * r) * 3600 // 120


def check(r=2):
    count = length = 0
    for t in range(3601):
        if t < 3600 and t // 3 % 2 == t // 4 % 2 == t // 5 % 2 == 0:
            length += 1
        else:
            count += length == r
            length = 0
    return count

