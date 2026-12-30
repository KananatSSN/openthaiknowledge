"""ข้อ 22 — O = 53 − 22, A = 59 − 31 and everybody can give blood to AB.

``check`` tries whole percentages; r is the group that receives the blood."""
PARAMS = {'r': 'AB'}
ANSWER = 100
VARIANTS = [{'r': 'O'}]


def solve(r='AB'):
    o = 53 - 22
    a = 59 - o
    share = {'O': o, 'A': a, 'B': 22, 'AB': 100 - o - a - 22}
    return sum(v for g, v in share.items() if g == 'O' or set(g) <= set(r))


def check(r='AB'):
    give = {'O': ('O',), 'A': ('O', 'A'), 'B': ('O', 'B'), 'AB': ('O', 'A', 'B', 'AB')}
    out = set()
    for o in range(101):
        for a in range(101 - o):
            s = {'O': o, 'A': a, 'B': 22, 'AB': 100 - 22 - o - a}
            if s['AB'] >= 0 and sum(s[g] for g in give['B']) == 53 and sum(s[g] for g in give['A']) == 59:
                out.add(sum(s[g] for g in give[r]))
    return out.pop() if len(out) == 1 else None

