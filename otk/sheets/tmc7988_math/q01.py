"""ข้อ 1 — The factors are x − 5 and x − 15, so the product is x² − 20x + 75.

The answer is the option letter; ``check`` multiplies the numbers; n is the number of terms."""
PARAMS = {'n': 5}
ANSWER = 'E'
VARIANTS = [{'n': 4}]


def solve(n=5):
    a, b = n, n * (n + 1) // 2
    options = {(10, -75): 'A', (-10, 75): 'B', (0, -25): 'C', (20, -75): 'D', (-20, 75): 'E'}
    return options.get((-a - b, a * b), 'ไม่มี')


def check(n=5):
    x = sum(10 ** k for k in range(1, n + 1))
    v = sum(10 ** k - 1 for k in range(1, n + 1)) * sum(10 ** k - k for k in range(1, n + 1))
    options = {'A': x * x + 10 * x - 75, 'B': x * x - 10 * x + 75, 'C': x * x - 25, 'D': x * x + 20 * x - 75, 'E': x * x - 20 * x + 75}
    return next((k for k, w in options.items() if w == v), 'ไม่มี')

