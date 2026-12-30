"""ข้อ 26 — 13 sunny and 6 rainy days need one more of each, and no rain after the 28th. The answer is the option number.

``check`` tests the options on the whole month; w is the weather of 28 days (S sun, C cloud, R rain)."""
PARAMS = {'w': 'SSCRSCRSSSCRCSSCSRCSCCSCRSSR', 'o': ('SC', 'SR', 'CS', 'RS', 'RC')}
ANSWER = 2
VARIANTS = [{'w': 'SSCRSCRSSSCRCSSCSRCSCCSCRSSR', 'o': ('SC', 'CS', 'SR', 'RS', 'RC')}]


def solve(w='SSCRSCRSSSCRCSSCSRCSCCSCRSSR', o=('SC', 'SR', 'CS', 'RS', 'RC')):
    assert len(w) == 28
    need = [k for k, x in enumerate(o, 1) if w.count('S') + x.count('S') == 2 * (w.count('R') + x.count('R')) and not (w[-1] == 'R' and x[0] == 'R')]
    return need[0] if len(need) == 1 else None


def check(w='SSCRSCRSSSCRCSSCSRCSCCSCRSSR', o=('SC', 'SR', 'CS', 'RS', 'RC')):
    for k, x in enumerate(o, 1):
        month = list(w + x)
        rain = [d for d, ch in enumerate(month) if ch == 'R']
        sun = [d for d, ch in enumerate(month) if ch == 'S']
        if len(sun) == len(rain) * 2 and all(b - a > 1 for a, b in zip(rain, rain[1:])):
            return k
    return None

