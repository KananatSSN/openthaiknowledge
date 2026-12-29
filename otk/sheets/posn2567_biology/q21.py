"""Q21: vitamin B dissolves in water, so it needs no chylomicron (ข)."""

PICTURE = {
    'packed': 'fat_vitamin',
    'carried': 'b_vitamin',
    'escorted': 'helped',
    'short': 'short_fat',
}
# substance: (how it enters the cell, packed in a chylomicron, vessel it leaves by)
FACTS = {
    'fat_vitamin': ('through the lipid', True, 'lymph'),
    'b_vitamin': ('carrier', False, 'blood'),
    'helped': ('with a helper protein', False, 'blood'),
    'short_fat': ('through the lipid', False, 'blood'),
}
WANTED = {
    'packed': lambda f: f[1],
    'carried': lambda f: f[0] == "carrier",
    'escorted': lambda f: f[0] == "with a helper protein",
    'short': lambda f: f[0] == "through the lipid" and f[2] == "blood",
}


def solve(case='packed', parts=('fat_vitamin', 'b_vitamin', 'helped', 'short_fat')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='packed', parts=('fat_vitamin', 'b_vitamin', 'helped', 'short_fat')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'packed', "parts": ('fat_vitamin', 'b_vitamin', 'helped', 'short_fat')}
VARIANTS = [{"case": c, "parts": ('helped', 'fat_vitamin', 'short_fat', 'b_vitamin')} for c in PICTURE if c != 'packed']
ANSWER = solve(**PARAMS)
