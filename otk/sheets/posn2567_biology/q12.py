"""Q12: a homozygous normal mother and a colour-blind father have only children who see normally (ง is nearest)."""

PICTURE = {
    'none': 'pure_mother',
    'sons': 'carrier',
    'both': 'carrier_blind',
    'all_sons': 'blind_mother',
}
# parents: shares of (sons colour blind, daughters colour blind, daughters who carry)
FACTS = {
    'pure_mother': (0, 0, 1),
    'carrier': (0.5, 0, 0.5),
    'carrier_blind': (0.5, 0.5, 0.5),
    'blind_mother': (1, 0, 1),
}
WANTED = {
    'none': lambda f: f == (0, 0, 1),
    'sons': lambda f: f[:2] == (0.5, 0),
    'both': lambda f: f[1] > 0,
    'all_sons': lambda f: f[0] == 1,
}


def solve(case='none', parts=('pure_mother', 'carrier', 'carrier_blind', 'blind_mother')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='none', parts=('pure_mother', 'carrier', 'carrier_blind', 'blind_mother')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'none', "parts": ('pure_mother', 'carrier', 'carrier_blind', 'blind_mother')}
VARIANTS = [{"case": c, "parts": ('carrier_blind', 'pure_mother', 'blind_mother', 'carrier')} for c in PICTURE if c != 'none']
ANSWER = solve(**PARAMS)
