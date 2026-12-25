"""ข้อ 6 — T = sin x/cos² x − cos² x/sin² x = 2√3 − ⅓ at 60°, so 3T = 6√3 − 1.

``deg`` and ``m`` are the 60° and 3. ``check`` adds the terms."""
import math

PARAMS = {'deg': 60, 'm': 3}
ANSWER = 6 * math.sqrt(3) - 1
VARIANTS = [{'deg': 30}, {'deg': 45}, {'m': 5}]


def solve(deg, m):
    s, c2 = math.sin(math.radians(deg)), math.cos(math.radians(deg)) ** 2
    return m * (s / c2 - c2 / (1 - c2))


def check(deg, m):
    s, c = math.sin(math.radians(deg)), math.cos(math.radians(deg))
    return m * math.fsum(s ** n if n % 2 else -c ** n for n in range(1, 600))
