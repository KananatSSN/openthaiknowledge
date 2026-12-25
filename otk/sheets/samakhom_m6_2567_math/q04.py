"""ข้อ 4 — guardians never always tell the truth and sages always do, so there are 9,000 guardians and 6,000 sages: 3,000.

``people`` and ``truth`` are the 15,000 and 6,000. ``check`` lists the kinds of people that can exist."""
from itertools import product

PARAMS = {'people': 15000, 'truth': 6000}
ANSWER = 3000
VARIANTS = [{'truth': 9000}, {'truth': 7000}, {'people': 100, 'truth': 30}]


def solve(people, truth):
    return abs(people - 2 * truth)


def check(people, truth):
    kinds = [(g, s, t) for g, s, t in product((0, 1), repeat=3) if (g or s) and not (g and t) and not (s and not t)]
    guard = sage = 0
    for t, count in ((1, truth), (0, people - truth)):
        (g, s, _), = [k for k in kinds if k[2] == t]      # one kind only for each
        guard, sage = guard + g * count, sage + s * count
    return abs(guard - sage)
