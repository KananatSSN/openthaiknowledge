"""Q24: skeletal muscle is voluntary and smooth muscle is not; row ค has them reversed (ค)."""

PICTURE = {
    'will': 'skeletal',
    'gut': 'smooth',
    'heart': 'heart',
    'tendon': 'tendon',
}
# tissue: (nuclei in a cell, stripes?, branched?, does it shorten?)
FACTS = {
    'skeletal': ('many', True, False, True),
    'smooth': ('one', False, False, True),
    'heart': ('one', True, True, True),
    'tendon': ('one', False, False, False),
}
WANTED = {
    'will': lambda f: f[0] == "many",
    'gut': lambda f: f[3] and not f[1],
    'heart': lambda f: f[2],
    'tendon': lambda f: not f[3],
}


def solve(case='will', parts=('skeletal', 'smooth', 'heart', 'tendon')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='will', parts=('skeletal', 'smooth', 'heart', 'tendon')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The row that is wrong for (skeletal, smooth, heart)."""
    stripes = tuple(FACTS[k][1] for k in ("skeletal", "smooth", "heart"))
    willed = (True, False, False)
    rows = {"ก": tuple(FACTS[k][0] for k in ("skeletal", "smooth", "heart")) == ("many", "one", "one"), "ข": stripes == (True, False, True),
            "ค": willed == (False, True, False), "ง": True}
    return [mark for mark, true in rows.items() if not true]


PARAMS = {"case": 'will', "parts": ('skeletal', 'smooth', 'heart', 'tendon')}
VARIANTS = [{"case": c, "parts": ('heart', 'skeletal', 'tendon', 'smooth')} for c in PICTURE if c != 'will']
ANSWER = solve(**PARAMS)
