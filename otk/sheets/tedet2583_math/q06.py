"""ข้อ 6 — Slower, then faster, then evenly: the vase widens, narrows and ends in a straight neck. The answer is the option number.

``check`` fills the vases step by step; order lists them."""
PARAMS = {'order': ('A', 'B', 'C', 'D', 'E')}
ANSWER = 5
VARIANTS = [{'order': ('A', 'E', 'C', 'D', 'B')}]


def solve(order=('A', 'B', 'C', 'D', 'E')):
    return order.index('E') + 1


def check(order=('A', 'B', 'C', 'D', 'E')):
    # radii at even heights
    vase = {'A': (4, 5, 5, 4.7, 4.4, 4.1), 'B': (5, 5, 5, 5, 5, 5), 'C': (5, 4, 5, 5, 4, 5), 'D': (4, 5, 4, 5, 4, 5, 4), 'E': (3, 4, 5, 4, 2, 2)}

    def kind(r):
        out = []
        for a, b in zip(r, r[1:]):
            s = (b < a) - (b > a)                # 1: the level rises faster and faster
            if not out or out[-1] != s:
                out.append(s)
        return out
    ok = [k for k, v in enumerate(order, 1) if kind(vase[v]) == [-1, 1, 0]]
    return ok[0] if len(ok) == 1 else None

