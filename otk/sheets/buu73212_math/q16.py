"""ข้อ 16 — f = m x (x < a), x² − c (x ≥ a) (m = 3, a = 4, c = 4) โดยนิยาม: f(a) = a² − c = 12 = m a, so f is continuous, but the
left derivative is m = 3 and the right derivative 2a = 8: f′(4) ไม่มี.

The answer is ("DNE", 3, 8). ``check`` evaluates the one-sided difference quotients.
"""

PARAMS = {"m": 3.0, "a": 4.0, "c": 4.0}
ANSWER = ("DNE", 3.0, 8.0)
VARIANTS = [{"m": 8.0, "c": -16.0}, {"a": 2.0, "c": -2.0}, {"m": 5.0, "a": 1.0, "c": -4.0}]
TOL = 1e-5


def solve(m=3.0, a=4.0, c=4.0):
    """With f(a) = a² − c: the left quotient tends to m only when m a = a² − c (continuity); otherwise it diverges."""
    left = m if abs(m * a - (a * a - c)) < 1e-12 else ("inf" if m * a < a * a - c else "-inf")
    right = 2 * a
    return ("DNE" if left != right else "exists", left, right)


def check(m=3.0, a=4.0, c=4.0):
    def f(x):
        return m * x if x < a else x * x - c

    h = 1e-7
    left_q = [(f(a - s) - f(a)) / -s for s in (1e-4, 1e-7)]
    if abs(left_q[1]) > 100 * abs(left_q[0]) + 1:
        left = "inf" if left_q[1] > 0 else "-inf"
    else:
        left = left_q[1]
    right = (f(a + h) - f(a)) / h
    same = not isinstance(left, str) and abs(left - right) < 1e-5
    return ("exists" if same else "DNE", left, right)
