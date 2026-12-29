"""ข้อ 98 — ∠CBD = 45 − 15 = 30°; with D the midpoint, cot rules give ∠ACD = 30°.

2·cot ∠ADC = cot B − cot A fixes A. ``check`` places C from the two angles and measures."""
import math

PARAMS = {'adc': 45, 'bcd': 15}
ANSWER = 30
VARIANTS = [{'adc': 60}, {'adc': 70, 'bcd': 25}, {'adc': 50, 'bcd': 20}]


def solve(adc=45, bcd=15):
    b = math.radians(adc - bcd)
    cot_a = 1 / math.tan(b) - 2 / math.tan(math.radians(adc))
    return 180 - adc - math.degrees(math.atan2(1, cot_a))


def check(adc=45, bcd=15):
    # D at the origin, A = (−1, 0), B = (1, 0), C at distance r on the ray above A's side
    b, c = math.radians(adc - bcd), math.radians(bcd)
    r = math.sin(b) / math.sin(c)
    C = (-r * math.cos(math.radians(adc)), r * math.sin(math.radians(adc)))
    u, v = (-1 - C[0], -C[1]), (-C[0], -C[1])
    return math.degrees(math.acos((u[0] * v[0] + u[1] * v[1]) / math.hypot(*u) / math.hypot(*v)))
