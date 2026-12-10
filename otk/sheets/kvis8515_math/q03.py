"""ข้อ I.3 — profit x(48 − x) − 8x − 300 = −(x − 20)² + 100 is largest at x = 20 bars.

The answer is x. ``solve`` takes the vertex (a − c)/2; ``check`` tries every whole x from 0 to a.
"""

PARAMS = {"a": 48, "c": 8, "wage": 300}
ANSWER = 20
VARIANTS = [{"a": 60}, {"c": 12}, {"a": 30, "c": 6, "wage": 50}]


def solve(a=48, c=8, wage=300):
    return (a - c) // 2


def check(a=48, c=8, wage=300):
    return max(range(a + 1), key=lambda x: x * (a - x) - c * x - wage)
