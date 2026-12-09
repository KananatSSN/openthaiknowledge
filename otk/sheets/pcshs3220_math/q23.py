"""ข้อ 21.3 — each "both" count includes those with all three (the tutor's reading): the regions are 25, 50, 15 alone, 80 − 30,
45 − 30, 60 − 30 in pairs and 30 with all three. pupils: 25 + 50 + 15 + 50 + 15 + 30 + 30 = 215.

The answer is the count. ``solve`` adds regions; ``check`` builds the pupils as sets."""

PARAMS = {'o2': 25, 'o3': 50, 'o4': 15, 'p23': 80, 'p24': 45, 'p34': 60, 'all3': 30, 'what': None}
ANSWER = 215
VARIANTS = [{'o2': 30}, {'p23': 70, 'p34': 50}, {'all3': 20}]
NOTE = 'Each pair count includes the pupils who own all three.'


def solve(o2=25, o3=50, o4=15, p23=80, p24=45, p34=60, all3=30, what=None):
    reg = {"2": o2, "3": o3, "4": o4, "23": p23 - all3, "24": p24 - all3, "34": p34 - all3, "234": all3}
    return sum(v for k, v in reg.items() if what is None or what in k)


def check(o2=25, o3=50, o4=15, p23=80, p24=45, p34=60, all3=30, what=None):
    only = {"2": o2, "3": o3, "4": o4}
    pair = {frozenset("23"): p23, frozenset("24"): p24, frozenset("34"): p34}
    people = []
    for k, v in only.items():
        people += [{k}] * v
    for k, v in pair.items():
        people += [set(k)] * (v - all3)
    people += [set("234")] * all3
    return sum(1 for p in people if what is None or what in p)
