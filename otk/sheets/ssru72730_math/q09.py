"""ข้อ 1.9 — the line x = 1, (1 − y)/2 = z/3: with the common value s, y = 1 − 2s, z = 3s, so a direction is ⟨0, −2, 3⟩.

The answer is the direction, scaled so its z-component is 3. ``check`` takes two points of the line (solving the equations at
two values of z) and differences them.
"""

PARAMS = {"b": 2.0}
ANSWER = (0.0, -2.0, 3.0)
VARIANTS = [{"b": 1.0}, {"b": -4.0}, {"b": 0.5}]
TOL = 1e-12


def solve(b=2.0):
    """(1 − y)/b = z/3."""
    return (0.0, -b, 3.0)


def check(b=2.0):
    def point(z):
        return (1.0, 1 - b * z / 3, z)

    p, q = point(0.0), point(3.0)
    return tuple(v - u for u, v in zip(p, q))
