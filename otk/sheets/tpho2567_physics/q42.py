"""Experiment 3: มุม beta ระหว่างรางจาก sin(beta/2)=Dy/(2l) (องศา)."""

from math import acos, asin, degrees


def solve(gap_cm=3.5, length_cm=50.0):
    return degrees(2 * asin(gap_cm / (2 * length_cm)))


def check(gap_cm=3.5, length_cm=50.0):
    # Law of cosines on the isosceles triangle with two sides l and base Dy.
    return degrees(acos(1 - gap_cm**2 / (2 * length_cm**2)))


PARAMS = {"gap_cm": 3.5, "length_cm": 50.0}
VARIANTS = [{"gap_cm": 2.0, "length_cm": 40.0}, {"gap_cm": 8.0, "length_cm": 60.0}, {"gap_cm": 5.0, "length_cm": 30.0}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
