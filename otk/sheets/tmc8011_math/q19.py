"""ข้อ 19 — The farthest corners (4, 4) and (4, 6) of the square give 16 + 9 = 25 ≤ 36, so S ⊂ T.

``check`` compares the sets on a net; r is the 36."""
PARAMS = {'r': 36}
ANSWER = 'S ⊂ T'
VARIANTS = [{'r': 16}]


def solve(r=36):
    # S is open, so it is inside when its corners satisfy ≤; for 16 the point (4.1, 5.9) is outside T
    return 'S ⊂ T' if 4 * 4 + 9 <= r else 'ไม่มี'


def check(r=36):
    pts = [(i / 16, j / 16) for i in range(0, 193) for j in range(0, 193)]
    S = {(x, y) for x, y in pts if abs(x - 5) < 1 and abs(y - 5) < 1}
    T = {(x, y) for x, y in pts if 4 * (x - 6) ** 2 + 9 * (y - 5) ** 2 <= r}
    options = {'T ⊂ S': T <= S, 'S ⊂ T': S <= T, 'S ∩ T = ∅': not S & T, 'S ∪ T = S': S | T == S}
    return ', '.join(k for k, ok in options.items() if ok) or 'ไม่มี'
