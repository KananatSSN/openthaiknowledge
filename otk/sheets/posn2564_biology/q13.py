"""Q13: with no crossing over a son gets one disease allele or the other, never both (ง is the false claim)."""

PICTURE = {
    'both': 'together',
    'well': 'healthy',
    'ald': 'ald',
    'fragile': 'fragile',
}
# son: (has the fragile X allele, has the ALD allele)
FACTS = {
    'healthy': (False, False),
    'fragile': (True, False),
    'ald': (False, True),
    'together': (True, True),
}
WANTED = {
    'both': lambda f: all(f),
    'well': lambda f: not any(f),
    'ald': lambda f: f == (False, True),
    'fragile': lambda f: f == (True, False),
}


def solve(case='both', parts=('healthy', 'fragile', 'ald', 'together')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='both', parts=('healthy', 'fragile', 'ald', 'together')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Alleles stay together on an X: (fragile X allele, ALD allele); Y carries neither."""
    father, mother = [(True, False), None], [(False, False), (False, True)]
    def ill(child):
        xs = [x for x in child if x]
        return any(x[0] for x in xs), all(x[1] for x in xs)
    young = [(m, f) for m in mother for f in father]
    girls = [c for c in young if None not in c]
    later = [(m, None) for m in ((True, False), (False, True))]             # sons of the daughter in ง
    claims = {"ก": sum(not any(ill(c)) for c in young) / len(young) == 0.25, "ข": ill((mother[1], None))[1] and not any(ill(mother)),
              "ค": all(ill(c)[0] for c in girls), "ง": any(all(ill(c)) for c in later)}
    return [mark for mark, holds in claims.items() if not holds]


PARAMS = {"case": 'both', "parts": ('healthy', 'fragile', 'ald', 'together')}
VARIANTS = [{"case": c, "parts": ('ald', 'healthy', 'together', 'fragile')} for c in PICTURE if c != 'both']
ANSWER = solve(**PARAMS)
