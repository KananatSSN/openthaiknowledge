"""Q96: the drawn hormone is estradiol, a steroid that slips through membranes unaided (ง)."""

PICTURE = {
    'steroid': 'steroid',
    'peptide': 'peptide',
    'carried': 'carried',
    'gate': 'gate',
}
# messenger: (how it acts, needs a protein in the membrane)
FACTS = {
    'steroid': ('slips through the membrane to a receptor inside', False),
    'peptide': ('binds a receptor on the skin that makes a second message', True),
    'carried': ('is let in by a carrier', True),
    'gate': ('opens a channel for ions', True),
}
WANTED = {
    'steroid': lambda f: not f[1],
    'peptide': lambda f: "second message" in f[0],
    'carried': lambda f: "carrier" in f[0],
    'gate': lambda f: "channel" in f[0],
}


def solve(case='steroid', parts=('steroid', 'peptide', 'carried', 'gate')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='steroid', parts=('steroid', 'peptide', 'carried', 'gate')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Claims about a four-ringed hormone with an aromatic ring."""
    kind = "steroid"
    claims = {"ก": False,                                   # men make a little too
              "ข": kind == "peptide", "ค": False,            # glands that feed the blood have no duct
              "ง": not FACTS[kind][1]}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'steroid', "parts": ('steroid', 'peptide', 'carried', 'gate')}
VARIANTS = [{"case": c, "parts": ('carried', 'steroid', 'gate', 'peptide')} for c in PICTURE if c != 'steroid']
ANSWER = solve(**PARAMS)
