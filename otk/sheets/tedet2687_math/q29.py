"""ข้อ 29 — 7 + 30 + 3 + 4 + 2; the shrimps and mushrooms are ready long before.

``check`` starts every step as early as possible; b is the time of the broth."""
PARAMS = {'b': 30}
ANSWER = 46
VARIANTS = [{'b': 35}]


def solve(b=30):
    return max(7 + b + 3, 5 + 2) + 4 + 2


def check(b=30):
    time = {'chop': 7, 'broth': b, 'clean': 5, 'spice': 3, 'fry': 2, 'cook': 4, 'serve': 2}
    after = {'broth': ('chop',), 'spice': ('broth',), 'fry': ('clean',), 'cook': ('spice', 'fry'), 'serve': ('cook',)}
    minute, begun, done = 0, {}, set()
    while 'serve' not in done:
        done |= {x for x, t in begun.items() if t + time[x] <= minute}
        for x in time:
            if x not in begun and set(after.get(x, ())) <= done:
                begun[x] = minute
        minute += 1
    return minute - 1

