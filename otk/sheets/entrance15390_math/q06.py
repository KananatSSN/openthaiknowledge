"""ข้อ 6 — g(f(x)) = x, so F(x) = x − 2x = −x.

``check`` looks at the values on a run of whole numbers."""
PARAMS = {'sign': -1}                           # g ∘ f + sign · f
ANSWER = '4'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    return '4' if abs(1 + 2 * sign) == 1 else '2'


def check(sign=-1):
    def f(x):
        return 2 * x

    def g(x):
        return 0 if x % 2 else x // 2
    v = [g(f(x)) + sign * f(x) for x in range(-60, 61)]
    one, onto = len(set(v)) == len(v), set(range(-20, 21)) <= set(v)
    return {(False, False): '1', (True, False): '2', (False, True): '3', (True, True): '4'}[one, onto]
