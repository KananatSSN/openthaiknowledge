"""ข้อ 30 — The posts are 45/tan 60° = 15√3 m apart, so B is 15√3 · tan 30° = 15 m high.

``check`` uses the similar triangles of the two sight lines."""
import math

PARAMS = {'high_a': 45, 'to_b': 30, 'to_a': 60}
ANSWER = 15
VARIANTS = [{'high_a': 60}, {'to_b': 45}, {'high_a': 24, 'to_a': 45}]


def solve(high_a=45, to_b=30, to_a=60):
    return high_a / math.tan(math.radians(to_a)) * math.tan(math.radians(to_b))


def check(high_a=45, to_b=30, to_a=60):
    line = high_a / math.sin(math.radians(to_a))                    # from the foot of B to the top of A
    apart = math.sqrt(line ** 2 - high_a ** 2)
    other = apart / math.cos(math.radians(to_b))
    return math.sqrt(other ** 2 - apart ** 2)
