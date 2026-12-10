"""ข้อ 5 — the week's spending is 138.50, 156.25, 152.00, 69.25, 312.50, 114.00 and 67.25: 1009.75, an average of 144.25 baht.

The answer is the average. Amounts are in satang. ``check`` uses floats in baht."""

from fractions import Fraction

PARAMS = {'sat': 13850, 'sun_more': 1775, 'mon_less': 425, 'fri_less': 24525}
ANSWER = 144.25
VARIANTS = [{'sat': 14000}, {'fri_less': 20000}, {'sun_more': 2000, 'mon_less': 600}]
TOL = 1e-6


def solve(sat=13850, sun_more=1775, mon_less=425, fri_less=24525):
    sat = Fraction(sat)
    sun = sat + sun_more
    mon = sun - mon_less
    week = [sat, sun, mon, sat / 2, 2 * sun, Fraction(3, 4) * mon, 2 * sun - fri_less]
    return float(sum(week) / 7 / 100)


def check(sat=13850, sun_more=1775, mon_less=425, fri_less=24525):
    s = sat / 100
    su = s + sun_more / 100
    mo = su - mon_less / 100
    we = 2 * su
    days = [s, su, mo, s / 2, we, 0.75 * mo, we - fri_less / 100]
    return round(sum(days) / 7, 9)
