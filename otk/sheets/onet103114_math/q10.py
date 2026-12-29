"""ข้อ 10 — The buildings are 20√3 apart, and the top of B is that much above the window: 20(1 + √3) metres.

``check`` uses the tangents."""
import math

PARAMS = {'window': 20}
ANSWER = 20 * (1 + math.sqrt(3))
VARIANTS = [{'window': 15}, {'window': 30}, {'window': 12}]


def solve(window=20):
    return window * (1 + math.sqrt(3))


def check(window=20):
    apart = window / math.tan(math.radians(30))
    return window + apart * math.tan(math.radians(45))
