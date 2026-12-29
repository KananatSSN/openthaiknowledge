"""Q6: an amino acid first loses its amino group (ก)."""

PICTURE = {
    'first': 'deamination',
    'gas': 'decarboxylation',
    'join': 'dehydration',
    'tag': 'phosphorylation',
}
# change: what leaves or joins
FACTS = {
    'deamination': 'ammonia leaves',
    'decarboxylation': 'carbon dioxide leaves',
    'dehydration': 'water leaves',
    'phosphorylation': 'phosphate joins',
}
WANTED = {
    'first': lambda f: f == "ammonia leaves",
    'gas': lambda f: f == "carbon dioxide leaves",
    'join': lambda f: f == "water leaves",
    'tag': lambda f: f == "phosphate joins",
}


def solve(case='first', parts=('deamination', 'decarboxylation', 'dehydration', 'phosphorylation')):
    return parts.index(PICTURE[case]) + 1


def check(case='first', parts=('deamination', 'decarboxylation', 'dehydration', 'phosphorylation')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'first', "parts": ('deamination', 'decarboxylation', 'dehydration', 'phosphorylation')}
VARIANTS = [{"case": c, "parts": ('dehydration', 'deamination', 'phosphorylation', 'decarboxylation')} for c in PICTURE if c != 'first']
ANSWER = solve(**PARAMS)
