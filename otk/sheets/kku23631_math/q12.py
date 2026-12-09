"""ข้อ 12 — 60 customers, 22 no coffee, 28 no cake, 18 both: 38 coffee and 32 cake, so 20 coffee only, 14 cake only, 34 exactly one and 8
neither. Only "20 coffee only" holds (option 3).

The answer is the true option. ``solve`` uses inclusion-exclusion; ``check`` builds the customers one by one.
"""

PARAMS = {"n": 60, "no_coffee": 22, "no_cake": 28, "both": 18}
ANSWER = 3
VARIANTS = [{"both": 22}, {"no_cake": 34}, {"n": 70, "no_coffee": 30}]
_CLAIMS = ((1, "none", 10), (2, "one", 32), (3, "coffee", 20), (4, "cake", 15))


def _pick(counts):
    hits = [o for o, k, v in _CLAIMS if counts[k] == v]
    return hits[0] if len(hits) == 1 else (tuple(hits) if hits else None)


def solve(n=60, no_coffee=22, no_cake=28, both=18):
    coffee, cake = n - no_coffee, n - no_cake
    return _pick({"none": n - (coffee + cake - both), "one": coffee + cake - 2 * both, "coffee": coffee - both, "cake": cake - both})


def check(n=60, no_coffee=22, no_cake=28, both=18):
    coffee, cake = n - no_coffee, n - no_cake
    people = [(1, 1)] * both + [(1, 0)] * (coffee - both) + [(0, 1)] * (cake - both)
    people += [(0, 0)] * (n - len(people))
    return _pick({"none": people.count((0, 0)), "one": sum(1 for p in people if sum(p) == 1),
                  "coffee": people.count((1, 0)), "cake": people.count((0, 1))})
