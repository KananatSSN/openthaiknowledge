"""Q3: a centriole has nine sets of tubules and none in the centre (ก)."""

PICTURE = {
    'nine': 'centriole',
    'power': 'midpiece',
    'genes': 'head',
    'tail': 'principal',
}
# cut: what it shows
FACTS = {
    'head': 'nucleus and acrosome',
    'midpiece': '9+2 tubules inside mitochondria',
    'principal': '9+2 tubules inside a fibrous sheath',
    'centriole': '9 triplets with none in the centre',
}
WANTED = {
    'nine': lambda f: "none in the centre" in f,
    'power': lambda f: "mitochondria" in f,
    'genes': lambda f: "nucleus" in f,
    'tail': lambda f: "fibrous" in f,
}


def solve(case='nine', parts=('head', 'midpiece', 'principal', 'centriole')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='nine', parts=('head', 'midpiece', 'principal', 'centriole')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test each claim on the sperm's parts."""
    tail = [FACTS[part].split(" tubules")[0] for part in ("midpiece", "principal")]
    breathing = [part for part, what in FACTS.items() if "mitochondria" in what]
    slider = "dynein"
    claims = {"ก": "none in the centre" in FACTS["centriole"], "ข": len(breathing) == len(FACTS), "ค": slider == "radial spoke", "ง": len(set(tail)) > 1}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'nine', "parts": ('head', 'midpiece', 'principal', 'centriole')}
VARIANTS = [{"case": c, "parts": ('principal', 'head', 'centriole', 'midpiece')} for c in PICTURE if c != 'nine']
ANSWER = solve(**PARAMS)
