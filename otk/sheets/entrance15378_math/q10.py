"""ข้อ 10 — 15 − 6 + t = 10 gives t = 1; A only is 5 − 2 − 2 + 1 = 2.

``check`` fills the regions and counts each option."""
PARAMS = {'u': 10, 'one': 5, 'two': 2}
ANSWER = '4'
VARIANTS = [{'u': 9}, {'u': 11}]
_SAID = (3, 3, 2, 2)


def solve(u=10, one=5, two=2):
    t = u - 3 * one + 3 * two
    values = (one - t, two - t, u - one, one - 2 * two + t)
    return ', '.join(str(i) for i, (v, s) in enumerate(zip(values, _SAID), 1) if v == s) or 'ไม่มี'


def check(u=10, one=5, two=2):
    for t in range(two + 1):
        pair, only = two - t, one - 2 * (two - t) - t
        members = ['A'] * only + ['B'] * only + ['C'] * only + ['AB'] * pair + ['AC'] * pair + ['BC'] * pair + ['ABC'] * t
        if only >= 0 and len(members) == u:
            tests = (lambda m: 'A' in m and not ('B' in m and 'C' in m), lambda m: 'A' in m and 'B' not in m and 'C' in m,
                     lambda m: ('A' in m or 'B' in m) and 'C' not in m, lambda m: m == 'A')
            return ', '.join(str(i) for i, (f, s) in enumerate(zip(tests, _SAID), 1) if sum(map(f, members)) == s) or 'ไม่มี'
