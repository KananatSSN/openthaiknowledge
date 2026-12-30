"""Q63: LH, curve B, restarts meiosis in the follicle and drives testosterone in men (ข)."""

PICTURE = {
    'lh': 'lh',
    'fsh': 'fsh',
    'oestrogen': 'oestrogen',
    'progesterone': 'progesterone',
}
# hormone: (made by, highest level, day of the highest level)
FACTS = {
    'lh': ('pituitary', 95, 14),
    'fsh': ('pituitary', 38, 14),
    'oestrogen': ('ovary', 60, 13),
    'progesterone': ('ovary', 66, 21),
}
WANTED = {
    'lh': lambda f: f[1] > 90,
    'fsh': lambda f: f[0] == "pituitary" and f[1] < 50,
    'oestrogen': lambda f: f[0] == "ovary" and f[2] < 14,
    'progesterone': lambda f: f[2] > 18,
}


def solve(case='lh', parts=('lh', 'fsh', 'oestrogen', 'progesterone')):
    return parts.index(PICTURE[case]) + 1


def check(case='lh', parts=('lh', 'fsh', 'oestrogen', 'progesterone')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Curves of the hormones behind the first polar body and behind a man's beard."""
    curve = {"fsh": "A", "lh": "B", "progesterone": "C", "oestrogen": "D"}
    top = max(FACTS, key=lambda name: FACTS[name][1])  # the surge restarts meiosis; the same hormone drives the testis
    pair = curve[top] + curve["lh"]
    options = {"ก": "AB", "ข": "BB", "ค": "AC", "ง": "CD"}
    return [mark for mark, said in options.items() if said == pair]


PARAMS = {"case": 'lh', "parts": ('lh', 'fsh', 'oestrogen', 'progesterone')}
VARIANTS = [{"case": c, "parts": ('oestrogen', 'lh', 'progesterone', 'fsh')} for c in PICTURE if c != 'lh']
ANSWER = solve(**PARAMS)
