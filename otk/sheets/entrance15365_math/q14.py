"""ข้อ 14 — 2x is even, so g(f(x)) = x and g ∘ f − f sends x to −x.

``check`` looks at the values on whole numbers from −300 to 300."""
PARAMS = {'m': 2}
ANSWER = '1'
VARIANTS = [{'m': 4}, {'m': 6}]                 # f(x) = mx


def solve(m=2):
    # x ↦ (m/2 − m)x for an even m
    k = -m // 2
    return '1' if abs(k) == 1 else '2' if k else '4'


def check(m=2):
    def g(n):
        return n // 2 if n % 2 == 0 else n
    span = range(-300, 301)
    values = [g(m * x) - m * x for x in span]
    one = len(set(values)) == len(values)
    onto = all(k in set(values) for k in range(-20, 21))
    return {(True, True): '1', (True, False): '2', (False, True): '3', (False, False): '4'}[one, onto]
