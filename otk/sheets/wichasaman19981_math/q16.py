"""ข้อ 16 — x²/25 − y²/600 = 1 and x²/1225 + y²/600 = 1 meet at (±7, ±24), a rectangle of perimeter 124.

Foci (±c, 0), |PA − PB| = d and QA + QB = s. ``check`` finds a corner from its two focal distances."""
import math

PARAMS = {'c': 25, 'd': 10, 's': 70}
ANSWER = 124
VARIANTS = [{'d': 14}, {'s': 80}, {'c': 5, 'd': 6, 's': 12}]


def solve(c=25, d=10, s=70):
    a2, A2 = d * d / 4, s * s / 4                # x²/a² − y²/(c² − a²) = 1, x²/A² + y²/(A² − c²) = 1
    p, q = c * c - a2, A2 - c * c
    x2 = a2 * A2 / (c * c)
    y2 = q * (1 - x2 / A2)
    assert math.isclose(x2 / a2 - y2 / p, 1)
    return 4 * (math.sqrt(x2) + math.sqrt(y2))


def check(c=25, d=10, s=70):
    far, near, base = (s + d) / 2, (s - d) / 2, 2 * c
    half = (far + near + base) / 2
    y = 2 * math.sqrt(half * (half - far) * (half - near) * (half - base)) / base    # Heron
    x = math.sqrt(far * far - y * y) - c
    return 4 * (abs(x) + y)
