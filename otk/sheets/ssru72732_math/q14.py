"""ข้อ 4.2 (digest 14) — lim_{(x,y)→(0,0)} xy/(x² + y²) does not exist: along y = mx it is m/(1 + m²), 0 on y = 0 and 1/2 on y = x.

A "show that" item; the answer records ("DNE", value along y = 0, value along y = x). ``check`` evaluates along both paths at
x = 10⁻⁹.
"""

PARAMS = {"k": 1.0}
ANSWER = ("DNE", 0.0, 0.5)
VARIANTS = [{"k": 2.0}, {"k": -1.0}, {"k": 0.5}]
TOL = 1e-12
NOTE = "A 'show that' item; recorded as the values along two paths."


def solve(k=1.0):
    """f = kxy/(x² + y²)."""
    return ("DNE", 0.0, k / 2)


def check(k=1.0):
    x = 1e-9
    a = k * x * 0.0 / (x * x)
    b = k * x * x / (2 * x * x)
    return ("DNE" if abs(a - b) > 1e-6 else "exists", a, b)
