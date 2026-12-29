"""ข้อ 4 — The integral of −|x| over a window of length 10 is largest when the window is centred at 0: a = −5.

``check`` scans the windows."""
PARAMS = {'L': 10}
ANSWER = -5
VARIANTS = [{'L': 6}]


def solve(L=10):
    return -L / 2


def check(L=10):
    def area(a):
        b = a + L
        return -(b * abs(b) - a * abs(a)) / 2
    return max((k / 10 for k in range(-200, 201)), key=area)
