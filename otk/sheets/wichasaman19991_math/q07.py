"""ข้อ 7 — The discount is constant on each age band, a step function, and age 40 is in (20, 60], so f(40) = 30.

The answer is (kind of function, f(age)). ``check`` builds the discount age by age."""

PARAMS = {'age': 40}
ANSWER = ('ฟังก์ชันขั้นบันได', 30)
VARIANTS = [{'age': 20}, {'age': 60}, {'age': 61}]


def solve(age=40):
    return ('ฟังก์ชันขั้นบันได', 50 if age <= 20 else 30 if age <= 60 else 40)


def check(age=40):
    f = dict.fromkeys(range(1, 21), 50) | dict.fromkeys(range(21, 61), 30) | dict.fromkeys(range(61, 101), 40)
    steps = {f[x + 1] - f[x] for x in range(1, 100)}
    jumps = sum(f[x + 1] != f[x] for x in range(1, 100))
    kind = 'ฟังก์ชันเชิงเส้น' if len(steps) == 1 else 'ฟังก์ชันขั้นบันได' if jumps == 2 else '?'
    return (kind, f[age])
