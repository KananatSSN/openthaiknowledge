"""ข้อ 4 — Option 4 sends 1 and 2 to 1, and option 3 sends 2 and 3 to 3: both are counterexamples.

``check`` looks for repeated values."""
PARAMS = {'step': 1}                            # option 3: n + step for even n
ANSWER = '3, 4'
VARIANTS = [{'step': 2}]


def solve(step=1):
    return '3, 4' if step % 2 else '4'


def check(step=1):
    rules = ((lambda n: n, range(-40, 41)), (lambda n: 2 * n, range(-40, 41)),
             (lambda n: n if n % 2 else n + step, range(1, 81)), (lambda n: (n + 1) // 2 if n % 2 else n // 2, range(1, 81)))
    return ', '.join(str(i) for i, (f, D) in enumerate(rules, 1) if len({f(n) for n in D}) < len(D))
