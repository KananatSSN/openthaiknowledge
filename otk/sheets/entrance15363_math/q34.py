"""ข้อ 34 — s = 0.25 · 60 = 15, so the scores differ by 0.6 and add to 1.5: 1.05 and 0.45, and 60 + 0.45 · 15 = 66.75.

``check`` tries quarter marks for วิทยา."""
PARAMS = {'mean': 60, 'cv': 0.25, 'gap': 9, 'total': 1.5}
ANSWER = '1.05, 66.75'
VARIANTS = [{'total': 1.2}, {'gap': 6}]


def solve(mean=60, cv=0.25, gap=9, total=1.5):
    s = mean * cv
    a = (total + gap / s) / 2
    return f'{a:g}, {mean + (total - a) * s:g}'


def check(mean=60, cv=0.25, gap=9, total=1.5):
    s = mean * cv
    b = next(k / 4 for k in range(0, 800) if abs((k / 4 - mean) / s + (k / 4 + gap - mean) / s - total) < 1e-9)
    return f'{round((b + gap - mean) / s, 9):g}, {b:g}'
