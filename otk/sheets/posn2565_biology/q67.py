"""Q67: insemination still needs an open tube, so it cannot help here (ก)."""

PICTURE = {
    'useless': 'insemination',
    'mix': 'dish',
    'inject': 'needle',
    'return': 'transfer',
}
# method: what is done
FACTS = {
    'insemination': 'sperm put into the womb',
    'dish': 'egg and sperm mixed in a dish',
    'needle': 'one sperm put into the egg',
    'transfer': 'embryo put into the womb',
}
WANTED = {
    'useless': lambda f: f.startswith("sperm") and "womb" in f,
    'mix': lambda f: "dish" in f,
    'inject': lambda f: "one sperm" in f,
    'return': lambda f: "embryo" in f,
}


def solve(case='useless', parts=('insemination', 'dish', 'needle', 'transfer')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='useless', parts=('insemination', 'dish', 'needle', 'transfer')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'useless', "parts": ('insemination', 'dish', 'needle', 'transfer')}
VARIANTS = [{"case": c, "parts": ('needle', 'insemination', 'transfer', 'dish')} for c in PICTURE if c != 'useless']
ANSWER = solve(**PARAMS)
