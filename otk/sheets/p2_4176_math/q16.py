"""ข้อ 16 — chocolate has the most pictures (7, so 14 pupils) (option 1).

The pictograph is {flavour: pictures}. The answer is the flavour with the most. ``check`` compares each flavour with every other."""

PARAMS = {'pics': {'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}}
ANSWER = "ช็อกโกแลต"
VARIANTS = [{'pics': {'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 9}}, {'pics': {'ช็อกโกแลต': 3, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}}, {'pics': {'ช็อกโกแลต': 2, 'วานิลลา': 6, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}}]


def solve(pics={'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}):
    best = max(pics.values())
    hits = [k for k, v in pics.items() if v == best]
    return hits[0] if len(hits) == 1 else None


def check(pics={'ช็อกโกแลต': 7, 'วานิลลา': 2, 'สตรอว์เบอร์รี': 4, 'กะทิ': 1}):
    for k, v in pics.items():
        if all(v > w for j, w in pics.items() if j != k):
            return k
    return None
