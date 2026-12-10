"""ข้อ 10 — the lines G–I–F, F–M–A, H–T–A and H–S–W each add to 19 with the letters 3 to 11 used once; with G + W = 19 every solution
has S + I + A = 18.

The answer is S + I + A (a tuple if it is not fixed). ``solve`` fixes the corners first; ``check`` tries every arrangement."""

PARAMS = {'lo': 3, 'hi': 11, 'line': 19, 'gw': 19}
ANSWER = 18
VARIANTS = [{'gw': 18}, {'gw': 17}, {'gw': 13}]
NOTE = 'The lines are read from the figure as the transcript describes it.'


def solve(lo=3, hi=11, line=19, gw=19):
    from itertools import permutations
    nums = list(range(lo, hi + 1))
    out = set()
    for F_, A, H in permutations(nums, 3):
        rest = [x for x in nums if x not in (F_, A, H)]
        M = line - F_ - A
        T = line - H - A
        if M not in rest or T not in rest or M == T:
            continue
        rest2 = [x for x in rest if x not in (M, T)]
        for G in rest2:
            I_ = line - G - F_
            W = gw - G
            S = line - H - W
            if len({G, I_, W, S}) == 4 and all(v in rest2 for v in (I_, W, S)):
                out.add(S + I_ + A)
    return out.pop() if len(out) == 1 else tuple(sorted(out))


def check(lo=3, hi=11, line=19, gw=19):
    from itertools import permutations
    out = set()
    for G, I_, F_, M, H, T, A, S, W in permutations(range(lo, hi + 1)):
        if G + I_ + F_ == line and F_ + M + A == line and H + T + A == line and H + S + W == line and G + W == gw:
            out.add(S + I_ + A)
    return out.pop() if len(out) == 1 else tuple(sorted(out))
