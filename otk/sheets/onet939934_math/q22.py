"""ข้อ 22 — The last three terms are rⁿ⁻³ times the first three, so rⁿ⁻³ = 4 and the last term is 22·4.

``check`` builds such sequences with several lengths."""
PARAMS = {'times': 4}
ANSWER = 88
VARIANTS = [{'times': 3}]


def solve(times=4):
    return 22 * times


def check(times=4):
    lasts = set()
    for n in (4, 5, 8):
        r = times ** (1 / (n - 3))
        s = [22 * r ** (k - 2) for k in range(n)]
        assert abs(sum(s[-3:]) - times * sum(s[:3])) < 1e-9
        lasts.add(round(s[-1], 9))
    assert len(lasts) == 1
    return lasts.pop()
