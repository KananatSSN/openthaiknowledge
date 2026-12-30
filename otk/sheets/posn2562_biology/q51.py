"""Q51: putting a plasmid into bacteria is transformation; transduction needs a phage (ข is false)."""

PICTURE = {
    'naked': 'naked',
    'virus': 'virus',
    'bridge': 'bridge',
    'split': 'split',
}
# way: how the DNA arrives
FACTS = {
    'naked': 'bare DNA slips in from outside',
    'virus': 'a phage brings DNA in',
    'bridge': 'one cell hands DNA over a bridge',
    'split': 'the cell divides and shares copies',
}
WANTED = {
    'naked': lambda f: "bare" in f,
    'virus': lambda f: "phage" in f,
    'bridge': lambda f: "bridge" in f,
    'split': lambda f: "divides" in f,
}


def solve(case='naked', parts=('naked', 'virus', 'bridge', 'split')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='naked', parts=('naked', 'virus', 'bridge', 'split')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the claims about cloning a human gene."""
    used = "naked"                                          # a plasmid is taken up as bare DNA
    claims = {"ก": True, "ข": "phage" in FACTS[used], "ค": True, "ง": True}      # introns stop direct use
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'naked', "parts": ('naked', 'virus', 'bridge', 'split')}
VARIANTS = [{"case": c, "parts": ('bridge', 'naked', 'split', 'virus')} for c in PICTURE if c != 'naked']
ANSWER = solve(**PARAMS)
