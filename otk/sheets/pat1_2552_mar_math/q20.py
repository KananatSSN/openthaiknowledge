"""ข้อ 20 — x = ½ gives 2/5 + 3/5 = 1, and the left side only falls, so it is the one solution: ก is wrong, ข is right.

``p``, ``q`` and ``n`` are the 4, 9 and 25. The answer is (ก, ข). ``check`` counts sign changes."""
PARAMS = {'p': 4, 'q': 9, 'n': 25}
ANSWER = (False, True)
VARIANTS = [{'p': 16, 'q': 16}, {'p': 20, 'q': 10}, {'p': 1, 'q': 1}]


def solve(p, q, n):
    # falling, and above 1 at x = 1 only if p + q > n
    return p + q > n, max(p, q) < n


def check(p, q, n):
    g = lambda x: (p / n) ** x + (q / n) ** x - 1
    xs = [-10.003 + k / 50 for k in range(1500)]
    roots = [a for a, b in zip(xs, xs[1:]) if g(a) * g(b) < 0]
    return all(x > 1 for x in roots), len(roots) <= 1
