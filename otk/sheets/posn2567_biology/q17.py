"""Q17: rice and pork need enzymes from salivary glands, stomach, pancreas and small intestine; the liver makes none (ง)."""

PICTURE = {
    'none': 'liver',
    'all': 'pancreas',
    'meat': 'stomach',
    'rice': 'salivary',
}
# organ: foods its enzymes break down
FACTS = {
    'salivary': ('starch',),
    'stomach': ('protein',),
    'pancreas': ('starch', 'protein', 'fat'),
    'liver': (),
}
WANTED = {
    'none': lambda f: not f,
    'all': lambda f: len(f) == 3,
    'meat': lambda f: f == ("protein",),
    'rice': lambda f: f == ("starch",),
}


def solve(case='none', parts=('salivary', 'stomach', 'pancreas', 'liver')):
    return parts.index(PICTURE[case]) + 1


def check(case='none', parts=('salivary', 'stomach', 'pancreas', 'liver')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option in which every organ makes a digestive enzyme (the gallbladder only stores bile)."""
    options = {"ก": ("salivary", "stomach", "liver"), "ข": ("salivary", "pancreas", "liver"),
               "ค": ("salivary", "stomach", "gallbladder"), "ง": ("salivary", "stomach", "pancreas")}
    return [mark for mark, organs in options.items() if all(FACTS.get(organ) for organ in organs)]


PARAMS = {"case": 'none', "parts": ('salivary', 'stomach', 'pancreas', 'liver')}
VARIANTS = [{"case": c, "parts": ('pancreas', 'salivary', 'liver', 'stomach')} for c in PICTURE if c != 'none']
ANSWER = solve(**PARAMS)
