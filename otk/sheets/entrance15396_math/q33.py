"""ข้อ 33 — 1/((n + 3)(n + 4)) telescopes to 1/4. 2 − 2 + 2 − … has no sum; in 3 the ratio is 1/r, so it converges;
1/2 + 1/4 + … rises and still converges.

``check`` adds terms and uses one example for each of 3 and 4."""
PARAMS = {'a': 3}                               # 1/((n + a)(n + a + 1))
ANSWER = '2'
VARIANTS = [{'a': 4}]


def solve(a=3):
    return '2' if a + 1 == 4 else 'ไม่มี'


def check(a=3):
    def part(f, n):
        return sum(f(k) for k in range(1, n + 1))

    def settles(f):
        return abs(part(f, 20001) - part(f, 20000)) < 1e-6 and abs(part(f, 20000) - part(f, 40000)) < 1e-4
    t = (settles(lambda n: 2 if n % 2 else -2), abs(part(lambda n: 1 / ((n + a) * (n + a + 1)), 20000) - 1 / 4) < 1e-3,
         not settles(lambda n: 0.5 ** n), not settles(lambda n: 0.5 ** n))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v) or 'ไม่มี'
