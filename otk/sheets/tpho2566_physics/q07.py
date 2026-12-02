"""Theory 1 g: รัศมียังผลของล้อ. SI units; numerical adaptation of a symbolic source part."""

from math import acos, sin


def solve(radius=0.3, depth=0.001):
    return radius - depth / 3


def check(radius=0.3, depth=0.001):
    theta = acos(1 - depth / radius)
    return radius * sin(theta) / theta


PARAMS = {"radius": 0.3, "depth": 0.001}
VARIANTS = [
    {"radius": 0.15, "depth": 0.001},
    {"radius": 0.44999999999999996, "depth": 0.001},
    {"radius": 0.6, "depth": 0.001},
]
TOL = 1e-05

ANSWER = 0.29966666666666664
