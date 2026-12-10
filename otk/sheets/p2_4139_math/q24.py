"""ข้อ 24 — strawberry and vanilla both have 5 pictures, so they tie.

The pictograph is {flavour: pictures}. The answer is the pair of flavours with equal counts, in chart order. ``check`` compares every pair."""

PARAMS = {'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}}
ANSWER = ("สตรอว์เบอร์รี่", "วานิลลา")
VARIANTS = [{'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 6, 'วานิลลา': 3}}, {'pics': {'สตรอว์เบอร์รี่': 4, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}}, {'pics': {'สตรอว์เบอร์รี่': 1, 'ช็อกโกแลต': 2, 'มะนาว': 3, 'วานิลลา': 2}}]


def solve(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}):
    from collections import Counter
    c = Counter(pics.values())
    tied = [k for k, v in pics.items() if c[v] == 2]
    return tuple(tied) if len(tied) == 2 else None


def check(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}):
    names = list(pics)
    pairs = [(a, b) for i, a in enumerate(names) for b in names[i + 1:] if pics[a] == pics[b]]
    return pairs[0] if len(pairs) == 1 else None
