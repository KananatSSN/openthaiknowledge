"""ข้อ 23 — chocolate has the most pictures (6), so the most pupils.

The pictograph is {flavour: pictures}. The answer is the flavour with the most. ``check`` compares each flavour with every other."""

PARAMS = {'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}}
ANSWER = "ช็อกโกแลต"
VARIANTS = [{'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 8, 'วานิลลา': 5}}, {'pics': {'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 3, 'มะนาว': 4, 'วานิลลา': 7}}, {'pics': {'สตรอว์เบอร์รี่': 9, 'ช็อกโกแลต': 2, 'มะนาว': 4, 'วานิลลา': 5}}]


def solve(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}):
    best = max(pics.values())
    hits = [k for k, v in pics.items() if v == best]
    return hits[0] if len(hits) == 1 else None


def check(pics={'สตรอว์เบอร์รี่': 5, 'ช็อกโกแลต': 6, 'มะนาว': 4, 'วานิลลา': 5}):
    for k, v in pics.items():
        if all(v > w for j, w in pics.items() if j != k):
            return k
    return None
