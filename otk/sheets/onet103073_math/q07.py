"""ข้อ 7 — ∠CAB = 60°, so AB = 60 cos 60° = 30 and AP = 30/cos 45° = 30√2.

``check`` uses the sine rule in triangle APC."""
import math

PARAMS = {'ac': 60, 'cap': 15, 'pab': 45}
ANSWER = 30 * 2 ** 0.5
VARIANTS = [{'ac': 80}, {'cap': 30, 'pab': 30}, {'cap': 20, 'pab': 40}]


def solve(ac=60, cap=15, pab=45):
    return ac * math.cos(math.radians(cap + pab)) / math.cos(math.radians(pab))


def check(ac=60, cap=15, pab=45):
    c = 90 - cap - pab
    apc = 180 - cap - c
    return ac * math.sin(math.radians(c)) / math.sin(math.radians(apc))
