"""Q66: girls are born with primary oocytes, boys with spermatogonia (ค)."""

PICTURE = {
    'girl_birth': 'girl_birth',
    'boy_birth': 'boy_birth',
    'girl_early': 'girl_early',
    'man': 'man',
}
# moment: what the germ cells do
FACTS = {
    'girl_early': 'egg mother cells multiply before birth',
    'girl_birth': 'primary oocytes wait in the first division',
    'boy_birth': 'spermatogonia rest',
    'man': 'primary spermatocytes form without end',
}
WANTED = {
    'girl_birth': lambda f: "oocytes" in f,
    'boy_birth': lambda f: "spermatogonia" in f,
    'girl_early': lambda f: "before birth" in f,
    'man': lambda f: "spermatocytes" in f,
}


def solve(case='girl_birth', parts=('girl_early', 'girl_birth', 'boy_birth', 'man')):
    return parts.index(PICTURE[case]) + 1


def check(case='girl_birth', parts=('girl_early', 'girl_birth', 'boy_birth', 'man')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Pair the cells of a newborn girl and boy."""
    girl = next(name for name in ("primary oocyte", "oogonia") if name in FACTS["girl_birth"])
    boy = next(name for name in ("primary spermatocyte", "spermatogonia") if name in FACTS["boy_birth"])
    rows = {"ก": ("primary oocyte", "primary spermatocyte"), "ข": ("oogonia", "spermatogonia"),
            "ค": ("primary oocyte", "spermatogonia"), "ง": ("secondary oocyte", "primary spermatocyte")}
    return [mark for mark, row in rows.items() if row == (girl, boy)]


PARAMS = {"case": 'girl_birth', "parts": ('girl_early', 'girl_birth', 'boy_birth', 'man')}
VARIANTS = [{"case": c, "parts": ('boy_birth', 'girl_early', 'man', 'girl_birth')} for c in PICTURE if c != 'girl_birth']
ANSWER = solve(**PARAMS)
