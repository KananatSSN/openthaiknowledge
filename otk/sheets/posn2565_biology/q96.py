"""Q96: the sarcomere shortens while myosin keeps its length (ก)."""

PICTURE = {
    'most': 'short',
    'tips': 'meeting',
    'none': 'pulled',
    'some': 'partial',
}
# stage: sarcomere length in micrometres, with myosin 1.6 and each actin 1.0
FACTS = {
    'pulled': 3.8,
    'partial': 2.8,
    'meeting': 2.0,
    'short': 1.7,
}
WANTED = {
    'most': lambda f: f < 2 * 1.0,
    'tips': lambda f: f == 2 * 1.0,
    'none': lambda f: f > 1.6 + 2 * 1.0,
    'some': lambda f: 2 * 1.0 < f < 1.6 + 2 * 1.0,
}


def solve(case='most', parts=('pulled', 'partial', 'meeting', 'short')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='most', parts=('pulled', 'partial', 'meeting', 'short')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def paper():
    """Test the four claims on how a skeletal muscle contracts."""
    myosin = {1.6 for _ in FACTS}
    store, binds, back = "smooth reticulum", "troponin", "pumped"
    claims = {"ก": min(FACTS.values()) < max(FACTS.values()) and len(myosin) == 1, "ข": store == "rough reticulum",
              "ค": binds == "actin", "ง": back == "diffuses"}
    return [mark for mark, holds in claims.items() if holds]


PARAMS = {"case": 'most', "parts": ('pulled', 'partial', 'meeting', 'short')}
VARIANTS = [{"case": c, "parts": ('meeting', 'pulled', 'short', 'partial')} for c in PICTURE if c != 'most']
ANSWER = solve(**PARAMS)
