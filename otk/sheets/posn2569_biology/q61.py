"""Q61: P (short gut, tiny caecum, pH 1.5) is a carnivore, Q (very long gut, large caecum) a herbivore, and R an
omnivore (ก)."""

PICTURE = {
    'meat': 'carnivore',
    'both': 'omnivore',
    'caecum': 'hindgut',
    'rumen': 'ruminant',
}
# animal: (gut length in body lengths, caecum size 0 to 3, stomach chambers)
FACTS = {
    'carnivore': (4, 0, 1),
    'omnivore': (8, 1, 1),
    'hindgut': (12, 3, 1),
    'ruminant': (25, 2, 4),
}
WANTED = {
    'meat': lambda f: f[0] == min(g[0] for g in FACTS.values()),
    'both': lambda f: f[1] == 1 and f[2] == 1,
    'caecum': lambda f: f[1] == 3,
    'rumen': lambda f: f[2] == 4,
}


def solve(case='meat', parts=('carnivore', 'omnivore', 'hindgut', 'ruminant')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='meat', parts=('carnivore', 'omnivore', 'hindgut', 'ruminant')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'meat', "parts": ('carnivore', 'omnivore', 'hindgut', 'ruminant')}
VARIANTS = [{"case": c, "parts": ('hindgut', 'carnivore', 'ruminant', 'omnivore')} for c in PICTURE if c != 'meat']
ANSWER = solve(**PARAMS)
