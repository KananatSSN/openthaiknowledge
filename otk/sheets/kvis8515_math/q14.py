"""ข้อ II.6 — n unit circles through a common point, centres on a regular n-gon of circumradius 1, each drawn without the arc inside its
neighbour: the hidden arc is π − 2π/n, so each shows π + 2π/n and the drawing has total length (n + 2)π (7π for the five-circle
picture). (n + 2)π = 123π gives n = 121.

The answer is n. ``check`` finds the hidden arc from the intersection of neighbouring circles (2 arccos(d/2), d = 2 sin(π/n)) and searches n.
"""

import math

PARAMS = {"L": 123}
ANSWER = 121
VARIANTS = [{"L": 7}, {"L": 10}, {"L": 52}]
NOTE = "The arrangement is inferred from the picture and its partly illegible caption, as the transcriber did."


def solve(L=123):
    return L - 2


def check(L=123):
    def total(n):
        d = 2 * math.sin(math.pi / n)
        return n * (2 * math.pi - 2 * math.acos(d / 2))

    return min(range(3, 1000), key=lambda n: abs(total(n) / math.pi - L))
