"""ข้อ 38 — 200 + 0.85x is more than x when x < 1333, so 4 is wrong; the slope and the value at 2000 are right.

``check`` tries incomes up to 20,000 baht."""
PARAMS = {'a': 200}
ANSWER = '4'
VARIANTS = [{'a': -200}]


def solve(a=200):
    return '4' if a > 0 else '2, 3'


def check(a=200):
    def y(x):
        return a + 0.85 * x
    t = (abs(y(5000) - y(4000) - 850) < 1e-6, abs(y(2000) - 1900) < 1e-6, abs(y(2000) - 1900) < 1e-6,
         all(x > y(x) for x in range(0, 20001, 50)))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v) or 'ไม่มี'
