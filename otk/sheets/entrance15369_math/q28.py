"""ข้อ 28 — 5 play both, and any of the other 29 can be deputy.

``check`` lists the players and the pairs."""
PARAMS = {'all': 30, 'foot': 17, 'basket': 18}
ANSWER = 145
VARIANTS = [{'foot': 20}, {'all': 32}]


def solve(all=30, foot=17, basket=18):
    return (foot + basket - all) * (all - 1)


def check(all=30, foot=17, basket=18):
    f, b = set(range(foot)), set(range(all - basket, all))
    return sum(1 for p in f & b for d in f | b if d != p)
