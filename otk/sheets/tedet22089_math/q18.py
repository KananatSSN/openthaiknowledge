"""ข้อ 18 — 1500 · 0.75 = 1125 and 1200 · 0.86 = 1032. The answer is the option number.

``check`` takes the discounts off; o lists shop and price."""
PARAMS = {'o': ('H900', 'H1290', 'G1032', 'G1125', 'same')}
ANSWER = 3
VARIANTS = [{'o': ('G1032', 'H900', 'H1290', 'G1125', 'same')}]


def solve(o=('H900', 'H1290', 'G1032', 'G1125', 'same')):
    h, g = 1500 * 75 // 100, 1200 * 86 // 100
    right = 'same' if h == g else f'H{h}' if h < g else f'G{g}'
    return o.index(right) + 1


def check(o=('H900', 'H1290', 'G1032', 'G1125', 'same')):
    price = {'H': 1500 - 15 * 25, 'G': 1200 - 12 * 14}
    fit = [k for k, x in enumerate(o, 1) if x != 'same' and price[x[0]] == int(x[1:]) == min(price.values())]
    return fit[0] if len(fit) == 1 else None

