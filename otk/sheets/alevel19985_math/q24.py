"""ข้อ 24 — The graph reaches the solid dot (2, 5) from the left and starts at the open dot (2, 2) on the right.

So the right limit 2 is less than the left limit, which equals f(2) = 5. ``check`` evaluates next to 2."""

PARAMS = {'left': 5, 'right': 2, 'value': 5}
ANSWER = 'ลิมิตขวา < ลิมิตซ้าย = f(2)'
VARIANTS = [{'value': 2}, {'left': 1, 'value': 1}, {'left': 4}]


def solve(left=5, right=2, value=5):
    items = sorted((('ลิมิตขวา', right), ('ลิมิตซ้าย', left), ('f(2)', value)), key=lambda t: t[1])
    out = items[0][0]
    for (_, a), (name, b) in zip(items, items[1:]):
        out += (' = ' if a == b else ' < ') + name
    return out


def check(left=5, right=2, value=5):
    def f(x):
        if x == 2:
            return value
        return 1 + (left - 1) * x / 2 if x < 2 else right * (4 - x) ** 2 / 4
    e = 1e-7
    names = {'ลิมิตขวา': round(f(2 + e), 4), 'ลิมิตซ้าย': round(f(2 - e), 4), 'f(2)': f(2)}
    groups = [' = '.join(n for n in names if names[n] == v) for v in sorted(set(names.values()))]
    return ' < '.join(groups)
