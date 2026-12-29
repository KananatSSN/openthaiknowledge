"""ข้อ 14 — AD · DB = CD² = 64 and AD + DB = 20 give 4 and 16, so AD is at most 16.

``check`` tests the right angle at C for each whole foot D."""
import math

PARAMS = {'hypotenuse': 20, 'height': 8}
ANSWER = 16
VARIANTS = [{'height': 6}, {'hypotenuse': 25, 'height': 12}]


def solve(hypotenuse=20, height=8):
    return (hypotenuse + math.sqrt(hypotenuse ** 2 - 4 * height ** 2)) / 2


def check(hypotenuse=20, height=8):
    return max(d for d in range(1, hypotenuse)
               if (d * d + height * height) + ((hypotenuse - d) ** 2 + height * height) == hypotenuse ** 2)
