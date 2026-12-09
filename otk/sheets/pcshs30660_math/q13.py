"""ข้อ 1.13 — Praw and Praew are not opposite, nor are Ploen and Praew, so Ploy faces Praew and Ploen faces Praw; Ploen wears black,
Ploy white, and purple sits next to Praw, so Praew is purple and Praw blue.

The answer is the colours of (Ploen, Ploy, Praw, Praew). ``solve`` seats people first; ``check`` assigns colours first."""

PARAMS = {'colours': ('ดำ', 'ขาว', 'ฟ้า', 'ม่วง')}
ANSWER = ('ดำ', 'ขาว', 'ฟ้า', 'ม่วง')
VARIANTS = [{'colours': ('black', 'white', 'blue', 'purple')}, {'colours': ('k', 'w', 'b', 'p')}, {'colours': ('1', '2', '3', '4')}]


def solve(colours=('ดำ', 'ขาว', 'ฟ้า', 'ม่วง')):
    from itertools import permutations
    blk, wht, blu, pur = colours
    out = set()
    for seat in permutations(range(4)):                       # seat[i] for Ploen, Ploy, Praw, Praew
        opp = lambda a, b: (seat[a] - seat[b]) % 4 == 2
        nxt = lambda a, b: (seat[a] - seat[b]) % 4 in (1, 3)
        if opp(0, 3) or opp(2, 3):
            continue
        for col in permutations(colours):
            who = {c: i for i, c in enumerate(col)}
            if nxt(who[pur], 2) and opp(3, who[wht]) and opp(2, who[blk]):
                out.add(col)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(colours=('ดำ', 'ขาว', 'ฟ้า', 'ม่วง')):
    from itertools import permutations
    blk, wht, blu, pur = colours
    out = set()
    for col in permutations(colours):
        for seat in permutations(range(4)):
            pos = dict(zip(col, seat))
            P = lambda i: seat[i]
            if (pos[pur] - P(2)) % 4 not in (1, 3):
                continue
            if (P(3) - pos[wht]) % 4 != 2 or (P(0) - P(3)) % 4 == 2 or (P(2) - P(3)) % 4 == 2 or (P(2) - pos[blk]) % 4 != 2:
                continue
            out.add(col)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
