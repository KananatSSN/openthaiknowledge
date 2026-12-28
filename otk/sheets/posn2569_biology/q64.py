"""Q64: substance Y gives much enzyme and little bicarbonate, so it brings out cholecystokinin (ง); X gives bicarbonate,
the work of secretin."""

PICTURE = {
    'cck': 'fat_and_peptides',
    'secretin': 'acid',
    'both': 'both',
    'neither': 'salt_water',
}
# put into the duodenum: (HCO3- level, enzyme level)
FACTS = {
    'acid': (85, 20),
    'fat_and_peptides': (20, 85),
    'both': (85, 85),
    'salt_water': (20, 20),
}
WANTED = {
    'cck': lambda f: f[1] > f[0],
    'secretin': lambda f: f[0] > f[1],
    'both': lambda f: min(f) > 50,
    'neither': lambda f: max(f) < 50,
}


def solve(case='cck', parts=('acid', 'fat_and_peptides', 'both', 'salt_water')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='cck', parts=('acid', 'fat_and_peptides', 'both', 'salt_water')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'cck', "parts": ('acid', 'fat_and_peptides', 'both', 'salt_water')}
VARIANTS = [{"case": c, "parts": ('both', 'acid', 'salt_water', 'fat_and_peptides')} for c in PICTURE if c != 'cck']
ANSWER = solve(**PARAMS)
