"""Q7: only DNA is found in both plants and animals (ก)."""

PICTURE = {
    'both': 'dna',
    'store': 'glycogen',
    'wall': 'cellulose',
    'gel': 'brush',
}
# molecule: what it is built of
FACTS = {
    'glycogen': 'glucose in branched chains',
    'cellulose': 'glucose in straight chains side by side',
    'dna': 'two strands of nucleotides',
    'brush': 'protein cores with sugar chains',
}
WANTED = {
    'both': lambda f: "nucleotides" in f,
    'store': lambda f: "branched" in f,
    'wall': lambda f: "side by side" in f,
    'gel': lambda f: "protein cores" in f,
}


def solve(case='both', parts=('glycogen', 'cellulose', 'dna', 'brush')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('glycogen', 'cellulose', 'dna', 'brush')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Where each molecule is found, what is burnt for energy and what DNA codes for directly."""
    found = {"A": {"animal"}, "B": {"plant"}, "C": {"plant", "animal"}, "D": {"animal"}}
    fuel, coded, kind_of_d = {"A"}, set(), "proteoglycan"
    claims = {"ก": [x for x in found if len(found[x]) == 2] == ["C"], "ข": fuel == {"A", "B"}, "ค": {"A", "B", "D"} <= coded, "ง": kind_of_d == "glycoprotein"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'both', "parts": ('glycogen', 'cellulose', 'dna', 'brush')}
VARIANTS = [{"case": c, "parts": ('dna', 'glycogen', 'brush', 'cellulose')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
