"""Q62: water moves in dead cells and food in living ones (ก)."""

PICTURE = {
    'spring': 'spring',
    'pull': 'pull',
    'push': 'push',
    'summer': 'summer',
}
# flow: (pipe, direction, what drives it)
FACTS = {
    'pull': ('xylem', 'up', 'water leaving the leaf'),
    'push': ('xylem', 'up', 'salts gathered in the root at night'),
    'summer': ('phloem', 'down', 'sugar made in the leaf'),
    'spring': ('phloem', 'up', 'sugar stored in the root'),
}
WANTED = {
    'spring': lambda f: f[:2] == ("phloem", "up"),
    'pull': lambda f: "leaving" in f[2],
    'push': lambda f: "salts" in f[2],
    'summer': lambda f: f[1] == "down",
}


def solve(case='spring', parts=('pull', 'push', 'summer', 'spring')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='spring', parts=('pull', 'push', 'summer', 'spring')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Compare the rows of the table with the four flows."""
    ways = lambda pipe: {f[1] for f in FACTS.values() if f[0] == pipe}
    water_at_night = any("night" in f[2] for f in FACTS.values() if f[0] == "xylem")
    claims = {"ก": True, "ข": ways("phloem") == {"down"}, "ค": not water_at_night, "ง": not water_at_night}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'spring', "parts": ('pull', 'push', 'summer', 'spring')}
VARIANTS = [{"case": c, "parts": ('summer', 'pull', 'spring', 'push')} for c in PICTURE if c != 'spring']
ANSWER = solve(**PARAMS)
