"""Q97: in toxic goitre thyroxine is high and holds TSH low (ค)."""

PICTURE = {
    'toxic': 'antibody',
    'iodine': 'no_iodine',
    'tumour': 'tumour',
    'failure': 'failure',
}
# person: (thyroxine, TSH), where 1 is normal
FACTS = {
    'antibody': (1.8, 0.2),
    'no_iodine': (0.3, 1.8),
    'tumour': (1.8, 1.8),
    'failure': (0.3, 0.2),
}
WANTED = {
    'toxic': lambda f: f[0] > 1 > f[1],
    'iodine': lambda f: f[0] < 1 < f[1],
    'tumour': lambda f: min(f) > 1,
    'failure': lambda f: max(f) < 1,
}


def solve(case='toxic', parts=('antibody', 'no_iodine', 'tumour', 'failure')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='toxic', parts=('antibody', 'no_iodine', 'tumour', 'failure')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Antibodies drive the gland, and thyroxine holds TSH back."""
    thyroxine = "high"
    tsh = {"high": "low", "low": "high"}[thyroxine]
    options = {"ก": ("low", "low"), "ข": ("low", "high"), "ค": ("high", "low"), "ง": ("high", "high")}
    return [mark for mark, levels in options.items() if levels == (thyroxine, tsh)]


PARAMS = {"case": 'toxic', "parts": ('antibody', 'no_iodine', 'tumour', 'failure')}
VARIANTS = [{"case": c, "parts": ('tumour', 'antibody', 'failure', 'no_iodine')} for c in PICTURE if c != 'toxic']
ANSWER = solve(**PARAMS)
