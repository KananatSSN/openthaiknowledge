"""ข้อ 15 — 23.54 > 23.30 > 23.05: A E D. The answer is the option number.

``check`` compares neighbours; e is the price of E."""
PARAMS = {'e': 23.3}
ANSWER = 4
VARIANTS = [{'e': 23.8}]


def solve(e=23.3):
    return 4 if 23.05 < e < 23.54 else None


def check(e=23.3):
    p = {'A': 2354, 'B': 1673, 'C': 2079, 'D': 2305, 'E': round(100 * e)}
    return next((k for k, w in enumerate(('ABC', 'BCD', 'CDA', 'AED'), 1) if all(p[a] > p[b] for a, b in zip(w, w[1:]))), None)

