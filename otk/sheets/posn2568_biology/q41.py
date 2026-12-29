"""Q41: taro is a corm, potato a tuber and galangal a rhizome, all stems (ง)."""

PICTURE = {
    'not_stem': 'sweet_potato',
    'eyes': 'potato',
    'flat': 'ginger',
    'upright': 'taro',
}
# store: (organ, form)
FACTS = {
    'potato': ('stem', 'tuber'),
    'ginger': ('stem', 'rhizome'),
    'taro': ('stem', 'corm'),
    'sweet_potato': ('root', 'root'),
}
WANTED = {
    'not_stem': lambda f: f[0] == "root",
    'eyes': lambda f: f[1] == "tuber",
    'flat': lambda f: f[1] == "rhizome",
    'upright': lambda f: f[1] == "corm",
}


def solve(case='not_stem', parts=('potato', 'ginger', 'taro', 'sweet_potato')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='not_stem', parts=('potato', 'ginger', 'taro', 'sweet_potato')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option made of stems only."""
    organ = {"cassava": "root", "fingerroot": "stem", "yam bean": "root", "sweet potato": "root", "ginger": "stem",
             "potato": "stem", "radish": "root", "water chestnut": "stem", "taro": "stem", "galangal": "stem"}
    options = {"ก": ("cassava", "fingerroot", "yam bean"), "ข": ("sweet potato", "cassava", "ginger"),
               "ค": ("potato", "radish", "water chestnut"), "ง": ("taro", "potato", "galangal")}
    return [mark for mark, plants in options.items() if all(organ[plant] == "stem" for plant in plants)]


PARAMS = {"case": 'not_stem', "parts": ('potato', 'ginger', 'taro', 'sweet_potato')}
VARIANTS = [{"case": c, "parts": ('taro', 'potato', 'sweet_potato', 'ginger')} for c in PICTURE if c != 'not_stem']
ANSWER = solve(**PARAMS)
