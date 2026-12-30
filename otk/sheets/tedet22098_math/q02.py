"""ข้อ 2 — Four full vessels hold 1.12 kg and the fifth 0.18 kg. The answer is the option number.

``check`` fills the vessels in hundredths; o lists 100 times the options."""
PARAMS = {'o': (408, 410, 510, 518, 618)}
ANSWER = 4
VARIANTS = [{'o': (518, 408, 410, 510, 618)}]


def solve(o=(408, 410, 510, 518, 618)):
    full, rest = divmod(130, 28)
    return o.index(100 * (full + 1) + rest) + 1


def check(o=(408, 410, 510, 518, 618)):
    left, n = 130, 0
    while left > 0:
        n, last, left = n + 1, min(left, 28), left - 28
    return next(k for k, x in enumerate(o, 1) if x == 100 * n + last)

