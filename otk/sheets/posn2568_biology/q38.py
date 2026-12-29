"""Q38: the ovary belongs to the sporophyte and pollen is the male gametophyte (ค)."""

PICTURE = {
    'male_game': 'pollen_tube',
    'female_game': 'embryo_sac',
    'male_spore': 'anther',
    'fruit': 'ovary_wall',
}
# part: (generation, sex of the organ)
FACTS = {
    'anther': ('sporophyte', 'male'),
    'pollen_tube': ('gametophyte', 'male'),
    'ovary_wall': ('sporophyte', 'female'),
    'embryo_sac': ('gametophyte', 'female'),
}
WANTED = {
    'male_game': lambda f: f == ("gametophyte", "male"),
    'female_game': lambda f: f == ("gametophyte", "female"),
    'male_spore': lambda f: f == ("sporophyte", "male"),
    'fruit': lambda f: f == ("sporophyte", "female"),
}


def solve(case='male_game', parts=('anther', 'pollen_tube', 'ovary_wall', 'embryo_sac')):
    return parts.index(PICTURE[case]) + 1


def check(case='male_game', parts=('anther', 'pollen_tube', 'ovary_wall', 'embryo_sac')):
    found = [mark for mark, part in zip((1, 2, 3, 4), parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'male_game', "parts": ('anther', 'pollen_tube', 'ovary_wall', 'embryo_sac')}
VARIANTS = [{"case": c, "parts": ('ovary_wall', 'anther', 'embryo_sac', 'pollen_tube')} for c in PICTURE if c != 'male_game']
ANSWER = solve(**PARAMS)
