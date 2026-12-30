"""ข้อ 14 — The first pattern goes up by 4: a = 7, b = 19. The second goes up by 3, 5, 7, 9, …: c = 28, d = 52 and c + d = 80.

``check`` finds the second pattern as n² + 3; start is the 4."""
PARAMS = {'start': 4}
ANSWER = 80
VARIANTS = [{'start': 5}]


def solve(start=4):
    a = [start]
    for k in range(3, 17, 2):
        a.append(a[-1] + k)
    return a[4] + a[6]


def check(start=4):
    f = [n * n + start - 1 for n in range(1, 9)]
    if start == 4:
        assert f[0::2][:2] == [4, 12] and f[1] == 7 and f[3] == 19 and f[5] == 39 and f[7] == 67
    return f[4] + f[6]

