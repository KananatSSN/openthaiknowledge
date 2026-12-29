"""Q99: sea cucumbers, earthworms and jellyfish push against water inside; a lobster has an outer skeleton (ง)."""

PICTURE = {
    'hard': 'lobster',
    'rings': 'earthworm',
    'bell': 'jellyfish',
    'feet': 'sea_cucumber',
}
# animal: (support, what it moves with)
FACTS = {
    'earthworm': ('water inside', 'ring and long muscles in segments'),
    'jellyfish': ('water inside', 'squeezing a bell'),
    'sea_cucumber': ('water inside', 'a soft wall and tube feet'),
    'lobster': ('outer skeleton', 'jointed legs'),
}
WANTED = {
    'hard': lambda f: f[0] == "outer skeleton",
    'rings': lambda f: "segments" in f[1],
    'bell': lambda f: "bell" in f[1],
    'feet': lambda f: "tube feet" in f[1],
}


def solve(case='hard', parts=('earthworm', 'jellyfish', 'sea_cucumber', 'lobster')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hard', parts=('earthworm', 'jellyfish', 'sea_cucumber', 'lobster')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose three animals all push against water inside."""
    options = {"ก": ("lobster", "sea_cucumber", "earthworm"), "ข": ("jellyfish", "lobster", "sea_cucumber"),
               "ค": ("earthworm", "jellyfish", "lobster"), "ง": ("sea_cucumber", "earthworm", "jellyfish")}
    return [mark for mark, animals in options.items() if all(FACTS[animal][0] == "water inside" for animal in animals)]


PARAMS = {"case": 'hard', "parts": ('earthworm', 'jellyfish', 'sea_cucumber', 'lobster')}
VARIANTS = [{"case": c, "parts": ('sea_cucumber', 'earthworm', 'lobster', 'jellyfish')} for c in PICTURE if c != 'hard']
ANSWER = solve(**PARAMS)
