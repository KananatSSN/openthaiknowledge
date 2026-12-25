"""ข้อ 2 — 70 students are in some club. Two or more: (30 − 20) + 5 = 15; exactly one: 70 − 15 = 55; drama or sport:
70 − 20 = 50. All three hold.

``claims`` are the three stated numbers. ``check`` fills the seven regions one way at a time."""
PARAMS = {'total': 80, 'maths': 30, 'only_maths': 20, 'drama_sport': 5, 'none': 10, 'claims': (15, 55, 50)}
ANSWER = 'กขค'
VARIANTS = [{'total': 90}, {'only_maths': 15}, {'none': 20, 'claims': (15, 45, 45)}]


def solve(total, maths, only_maths, drama_sport, none, claims):
    some = total - none
    two = maths - only_maths + drama_sport
    facts = (two, some - two, some - only_maths)
    return ''.join(n for n, a, b in zip('กขค', facts, claims) if a == b) or 'ไม่มี'


def check(total, maths, only_maths, drama_sport, none, claims):
    seen = set()
    for md in range(maths - only_maths + 1):
        for ms in range(maths - only_maths - md + 1):
            mds = maths - only_maths - md - ms
            rest = total - none - maths - drama_sport
            for d in range(rest + 1):
                regions = {'M': only_maths, 'MD': md, 'MS': ms, 'MDS': mds, 'DS': drama_sport, 'D': d, 'S': rest - d}
                seen.add((sum(v for k, v in regions.items() if len(k) >= 2),
                          sum(v for k, v in regions.items() if len(k) == 1),
                          sum(v for k, v in regions.items() if 'D' in k or 'S' in k)))
    assert len(seen) == 1
    return ''.join(n for n, a, b in zip('กขค', seen.pop(), claims) if a == b) or 'ไม่มี'
