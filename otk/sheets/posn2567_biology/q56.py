"""Q56: splitting water gives electrons to photosystem II (ก)."""

PICTURE = {
    'donor': 'splitting',
    'proton': 'synthase',
    'carrier': 'reducing',
    'carbon': 'fixing',
}
# step: what it does
FACTS = {
    'splitting': 'electrons to PS II',
    'synthase': 'ATP from proton flow',
    'reducing': 'NADPH',
    'fixing': '3-carbon acid first',
}
WANTED = {
    'donor': lambda f: f == "electrons to PS II",
    'proton': lambda f: f == "ATP from proton flow",
    'carrier': lambda f: f == "NADPH",
    'carbon': lambda f: f == "3-carbon acid first",
}


def solve(case='donor', parts=('splitting', 'synthase', 'reducing', 'fixing')):
    return parts.index(PICTURE[case]) + 1


def check(case='donor', parts=('splitting', 'synthase', 'reducing', 'fixing')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'donor', "parts": ('splitting', 'synthase', 'reducing', 'fixing')}
VARIANTS = [{"case": c, "parts": ('reducing', 'splitting', 'fixing', 'synthase')} for c in PICTURE if c != 'donor']
ANSWER = solve(**PARAMS)
