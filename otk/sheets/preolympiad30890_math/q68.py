"""ข้อ 68 — y² = 48·27 gives y = 36; the areas are 75·36/2 = 1350 and 27·36/2 = 486, total 1836.

``check`` finds AC = 45 first and scales the similar triangle."""
import math

PARAMS = {'bd': 48, 'dc': 27}
ANSWER = 1836
VARIANTS = [{'bd': 16, 'dc': 9}, {'bd': 32, 'dc': 18}, {'bd': 20, 'dc': 5}]


def solve(bd=48, dc=27):
    y = math.sqrt(bd * dc)
    return (bd + dc) * y / 2 + dc * y / 2


def check(bd=48, dc=27):
    bc = bd + dc
    ab, ac = math.sqrt(bd * bc), math.sqrt(dc * bc)
    whole = ab * ac / 2
    return whole * (1 + (ac / bc) ** 2)
