"""Q67: the trophoblast makes hCG, which keeps the corpus luteum going (ข)."""

PICTURE = {
    'rescue': 'blastocyst',
    'block': 'granules',
    'sweep': 'cilia',
    'enter': 'follicle',
}
# moment: what happens
FACTS = {
    'cilia': 'egg moved along',
    'follicle': 'sperm among follicle cells',
    'granules': 'coat hardens',
    'blastocyst': 'outer cells make hCG',
}
WANTED = {
    'rescue': lambda f: "hCG" in f,
    'block': lambda f: f == "coat hardens",
    'sweep': lambda f: f == "egg moved along",
    'enter': lambda f: "follicle" in f,
}


def solve(case='rescue', parts=('cilia', 'follicle', 'granules', 'blastocyst')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='rescue', parts=('cilia', 'follicle', 'granules', 'blastocyst')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'rescue', "parts": ('cilia', 'follicle', 'granules', 'blastocyst')}
VARIANTS = [{"case": c, "parts": ('granules', 'cilia', 'blastocyst', 'follicle')} for c in PICTURE if c != 'rescue']
ANSWER = solve(**PARAMS)
