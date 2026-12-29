"""Q93: some hormones are made in more than one gland; all need receptors, and some are amines (ข)."""

PICTURE = {
    'makers': 'two_makers',
    'steroid': 'inside',
    'peptide': 'surface',
    'silent': 'deaf',
}
# picture: what it shows
FACTS = {
    'two_makers': 'made in two places',
    'inside': 'receptor in the nucleus',
    'surface': 'receptor on the membrane',
    'deaf': 'no matching receptor',
}
WANTED = {
    'makers': lambda f: "two places" in f,
    'steroid': lambda f: "nucleus" in f,
    'peptide': lambda f: "membrane" in f,
    'silent': lambda f: f.startswith("no"),
}


def solve(case='makers', parts=('two_makers', 'inside', 'surface', 'deaf')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='makers', parts=('two_makers', 'inside', 'surface', 'deaf')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'makers', "parts": ('two_makers', 'inside', 'surface', 'deaf')}
VARIANTS = [{"case": c, "parts": ('surface', 'two_makers', 'deaf', 'inside')} for c in PICTURE if c != 'makers']
ANSWER = solve(**PARAMS)
