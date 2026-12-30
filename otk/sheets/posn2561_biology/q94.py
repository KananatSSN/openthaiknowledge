"""Q94: a bird's air sacs exchange no gas; human alveoli do (ง)."""

PICTURE = {
    'bird_sac': 'bird_sac',
    'bird_lung': 'bird_lung',
    'windpipe': 'windpipe',
    'alveolus': 'alveolus',
}
# part: (whose, does gas pass into the blood here?, what it is)
FACTS = {
    'bird_sac': ('bird', False, 'air sac, stores and moves air'),
    'bird_lung': ('bird', True, 'lung of fine tubes with one-way air'),
    'windpipe': ('human', False, 'windpipe, carries air'),
    'alveolus': ('human', True, 'tiny sacs at the ends of the tubes'),
}
WANTED = {
    'bird_sac': lambda f: f[:2] == ("bird", False),
    'bird_lung': lambda f: f[:2] == ("bird", True),
    'windpipe': lambda f: f[:2] == ("human", False),
    'alveolus': lambda f: f[:2] == ("human", True),
}


def solve(case='bird_sac', parts=('bird_sac', 'bird_lung', 'windpipe', 'alveolus')):
    return parts.index(PICTURE[case]) + 1


def check(case='bird_sac', parts=('bird_sac', 'bird_lung', 'windpipe', 'alveolus')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The true claim about the sacs of birds and people."""
    bird, human = FACTS["bird_sac"][1], FACTS["alveolus"][1]
    # A bird has about nine large sacs, a person hundreds of millions of tiny ones; alveoli hold no store of fresh air.
    claims = {"ก": bird and human, "ข": False, "ค": False, "ง": human and not bird}
    return [mark for mark, true in claims.items() if true]


PARAMS = {"case": 'bird_sac', "parts": ('bird_sac', 'bird_lung', 'windpipe', 'alveolus')}
VARIANTS = [{"case": c, "parts": ('windpipe', 'bird_sac', 'alveolus', 'bird_lung')} for c in PICTURE if c != 'bird_sac']
ANSWER = solve(**PARAMS)
