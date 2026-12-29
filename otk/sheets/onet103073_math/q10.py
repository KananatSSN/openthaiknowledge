"""ข้อ 10 — 100 people use something; sugar covers 40 of them, creamer alone 30, so milk alone is 30.

``check`` fills the regions of the diagram."""

PARAMS = {'n': 125, 'sugar': 40, 'cream': 50, 'both': 20, 'sugar_milk': 5, 'none': 25}
ANSWER = 30
VARIANTS = [{'none': 35}, {'cream': 45}, {'n': 150, 'both': 10}]


def solve(n=125, sugar=40, cream=50, both=20, sugar_milk=5, none=25):
    return n - none - sugar - (cream - both)


def check(n=125, sugar=40, cream=50, both=20, sugar_milk=5, none=25):
    regions = {'s': sugar - both - sugar_milk, 'c': cream - both, 'sc': both, 'sm': sugar_milk, '-': none}
    milk, = [m for m in range(n + 1) if m + sum(regions.values()) == n]
    return milk
