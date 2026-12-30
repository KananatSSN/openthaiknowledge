"""Q18: a frog pushes air into its lungs from the mouth, which is positive pressure breathing (ก)."""

PICTURE = {
    'push': 'frog',
    'pull': 'human',
    'sacs': 'bird',
    'tubes': 'insect',
}
# animal: how air gets in
FACTS = {
    'frog': 'mouth pushes air into the lungs',
    'human': 'diaphragm pulls air into the lungs',
    'bird': 'air sacs pass air one way through the lungs',
    'insect': 'tubes carry air straight to the tissues',
}
WANTED = {
    'push': lambda f: "pushes" in f,
    'pull': lambda f: "diaphragm" in f,
    'sacs': lambda f: "sacs" in f,
    'tubes': lambda f: "tubes" in f,
}


def solve(case='push', parts=('frog', 'human', 'bird', 'insect')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='push', parts=('frog', 'human', 'bird', 'insect')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the four claims on breathing."""
    claims = {"ก": "pushes" in FACTS["frog"], "ข": "relax" in "diaphragm and rib muscles contract",
              "ค": {"pons", "medulla"} == {"hypothalamus", "medulla"}, "ง": False}      # pulling air in uses energy
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'push', "parts": ('frog', 'human', 'bird', 'insect')}
VARIANTS = [{"case": c, "parts": ('bird', 'frog', 'insect', 'human')} for c in PICTURE if c != 'push']
ANSWER = solve(**PARAMS)
