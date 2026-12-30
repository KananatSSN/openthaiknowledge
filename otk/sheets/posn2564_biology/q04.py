"""Q4: with coenzyme Q stopped no electrons move on, so no proton gradient forms (ค)."""

PICTURE = {
    'q': 'carrier',
    'c': 'cytochrome',
    'pile': 'synthase',
    'leak': 'leak',
}
# membrane: what is wrong
FACTS = {
    'carrier': 'coenzyme Q stopped',
    'cytochrome': 'cytochrome c stopped',
    'synthase': 'ATP synthase stopped',
    'leak': 'holes in the membrane',
}
WANTED = {
    'q': lambda f: "coenzyme Q" in f,
    'c': lambda f: "cytochrome" in f,
    'pile': lambda f: "synthase" in f,
    'leak': lambda f: "holes" in f,
}


def solve(case='q', parts=('carrier', 'cytochrome', 'synthase', 'leak')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='q', parts=('carrier', 'cytochrome', 'synthase', 'leak')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Protons moved for one carrier of electrons, and what each fault stops."""
    pumps = {"I": 4, "III": 4, "IV": 2}
    nadh, fadh2 = sum(pumps.values()), pumps["III"] + pumps["IV"]
    flows = lambda blocked: not blocked                      # one stopped carrier backs up the whole line
    other_atp = 4                                            # glycolysis and the citric acid cycle
    claims = {"ก": nadh == fadh2, "ข": other_atp == 0, "ค": not flows("Q"), "ง": flows("c")}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'q', "parts": ('carrier', 'cytochrome', 'synthase', 'leak')}
VARIANTS = [{"case": c, "parts": ('synthase', 'carrier', 'leak', 'cytochrome')} for c in PICTURE if c != 'q']
ANSWER = solve(**PARAMS)
