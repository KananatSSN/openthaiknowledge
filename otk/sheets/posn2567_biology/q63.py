"""Q63: hot, dry air and open pores in strong sun make maize lose water fastest (ข)."""

PICTURE = {
    'fastest': 'noon_sun',
    'shut': 'drought_cam',
    'damp': 'dawn_rain',
    'evening': 'dusk',
}
# plant: (air in degrees Celsius, humidity in per cent, share of the pores open)
FACTS = {
    'dawn_rain': (24, 98, 0.5),
    'noon_sun': (38, 40, 1.0),
    'drought_cam': (38, 30, 0.0),
    'dusk': (29, 70, 0.3),
}
WANTED = {
    'fastest': lambda f: f[0] > 35 and f[2] > 0.5,
    'shut': lambda f: f[2] == 0,
    'damp': lambda f: f[1] > 90,
    'evening': lambda f: 0 < f[2] < 0.5,
}


def solve(case='fastest', parts=('dawn_rain', 'noon_sun', 'drought_cam', 'dusk')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='fastest', parts=('dawn_rain', 'noon_sun', 'drought_cam', 'dusk')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """The option whose air pulls hardest on open pores."""
    import math
    rows = {"ก": "dawn_rain", "ข": "noon_sun", "ค": "drought_cam", "ง": "dusk"}
    pull = {mark: 0.6108 * math.exp(17.27 * FACTS[row][0] / (FACTS[row][0] + 237.3)) * (1 - FACTS[row][1] / 100) * FACTS[row][2]
            for mark, row in rows.items()}
    return [max(pull, key=pull.get)]


PARAMS = {"case": 'fastest', "parts": ('dawn_rain', 'noon_sun', 'drought_cam', 'dusk')}
VARIANTS = [{"case": c, "parts": ('drought_cam', 'dawn_rain', 'dusk', 'noon_sun')} for c in PICTURE if c != 'fastest']
ANSWER = solve(**PARAMS)
