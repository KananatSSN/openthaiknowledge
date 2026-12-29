"""Q96: epinephrine and glucagon both make the liver break down glycogen (ค)."""

PICTURE = {
    'hungry': 'glucagon',
    'scared': 'epinephrine',
    'fed': 'insulin',
    'lasting': 'cortisol',
}
# hormone: what it makes a liver cell do
FACTS = {
    'glucagon': 'breaks glycogen, from the pancreas',
    'epinephrine': 'breaks glycogen, from the adrenal',
    'insulin': 'builds glycogen',
    'cortisol': 'makes glucose from amino acids',
}
WANTED = {
    'hungry': lambda f: "breaks" in f and "pancreas" in f,
    'scared': lambda f: "breaks" in f and "adrenal" in f,
    'fed': lambda f: "builds" in f,
    'lasting': lambda f: "amino" in f,
}


def solve(case='hungry', parts=('glucagon', 'epinephrine', 'insulin', 'cortisol')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hungry', parts=('glucagon', 'epinephrine', 'insulin', 'cortisol')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hungry', "parts": ('glucagon', 'epinephrine', 'insulin', 'cortisol')}
VARIANTS = [{"case": c, "parts": ('insulin', 'glucagon', 'cortisol', 'epinephrine')} for c in PICTURE if c != 'hungry']
ANSWER = solve(**PARAMS)
