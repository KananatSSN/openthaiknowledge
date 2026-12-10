"""ข้อ 28 — Cambodia (0.8 M) and Malaysia (3.2 M) differ by 2.4 M, more than the other pairs offered (option 3).

The answer is the option. Bar heights are read from the chart as the transcript gives them. ``check`` ranks all differences."""

PARAMS = {'bars': {'KH': 800000, 'LA': 1600000, 'MY': 3200000, 'SG': 900000, 'VN': 800000}, 'opts': (('VN', 'LA'), ('LA', 'MY'), ('KH', 'MY'), ('SG', 'VN'))}
ANSWER = 3
VARIANTS = [{'bars': {'KH': 800000, 'LA': 100000, 'MY': 3200000, 'SG': 900000, 'VN': 800000}}, {'bars': {'KH': 800000, 'LA': 1600000, 'MY': 3200000, 'SG': 4100000, 'VN': 800000}}, {'bars': {'KH': 800000, 'LA': 100000, 'MY': 3200000, 'SG': 900000, 'VN': 3000000}}]
NOTE = 'Bar heights are approximate readings of the chart.'


def solve(bars={'KH': 800000, 'LA': 1600000, 'MY': 3200000, 'SG': 900000, 'VN': 800000}, opts=(('VN', 'LA'), ('LA', 'MY'), ('KH', 'MY'), ('SG', 'VN'))):
    d = [abs(bars[a] - bars[b]) for a, b in opts]
    return d.index(max(d)) + 1


def check(bars={'KH': 800000, 'LA': 1600000, 'MY': 3200000, 'SG': 900000, 'VN': 800000}, opts=(('VN', 'LA'), ('LA', 'MY'), ('KH', 'MY'), ('SG', 'VN'))):
    best = sorted(range(len(opts)), key=lambda i: -abs(bars[opts[i][0]] - bars[opts[i][1]]))
    return best[0] + 1
