"""Q8: chitin is a chain of N-acetylglucosamine and is found in fungal walls (ค)."""

PICTURE = {
    'chitin': 'chitin',
    'cellulose': 'cellulose',
    'amylose': 'amylose',
    'glycogen': 'glycogen',
}
# chain: (unit, linkage, main branch points on each arm)
FACTS = {
    'chitin': ('N-acetylglucosamine', 'beta', 0),
    'cellulose': ('glucose', 'beta', 0),
    'amylose': ('glucose', 'alpha', 0),
    'glycogen': ('glucose', 'alpha', 4),
}
WANTED = {
    'chitin': lambda f: "acetyl" in f[0],
    'cellulose': lambda f: f[:2] == ("glucose", "beta"),
    'amylose': lambda f: f[1] == "alpha" and not f[2],
    'glycogen': lambda f: f[2] > 0,
}


def solve(case='chitin', parts=('chitin', 'cellulose', 'amylose', 'glycogen')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='chitin', parts=('chitin', 'cellulose', 'amylose', 'glycogen')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims against the four chains."""
    claims = {"ก": False,                                   # glucose carries an aldehyde
              "ข": FACTS["glycogen"][2] < FACTS["amylose"][2], "ค": "acetyl" in FACTS["chitin"][0], "ง": FACTS["cellulose"][1] == "alpha"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'chitin', "parts": ('chitin', 'cellulose', 'amylose', 'glycogen')}
VARIANTS = [{"case": c, "parts": ('amylose', 'chitin', 'glycogen', 'cellulose')} for c in PICTURE if c != 'chitin']
ANSWER = solve(**PARAMS)
