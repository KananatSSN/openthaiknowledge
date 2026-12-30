"""Q44: hydrogencarbonate with hydrogen ions is the main buffer outside cells (ข)."""

import math

PICTURE = {
    'slow_breath': 'slow_breath',
    'acid_made': 'acid_made',
    'fast_breath': 'fast_breath',
    'acid_lost': 'acid_lost',
}
# blood: (carbon dioxide in mmHg, hydrogencarbonate in mmol/L)
FACTS = {
    'slow_breath': (60, 24),
    'acid_made': (40, 12),
    'fast_breath': (20, 24),
    'acid_lost': (40, 40),
}
WANTED = {
    'slow_breath': lambda f: ph(*f) < 7.35 and f[0] > 45,
    'acid_made': lambda f: ph(*f) < 7.35 and f[1] < 22,
    'fast_breath': lambda f: ph(*f) > 7.45 and f[0] < 35,
    'acid_lost': lambda f: ph(*f) > 7.45 and f[1] > 28,
}


def solve(case='slow_breath', parts=('slow_breath', 'acid_made', 'fast_breath', 'acid_lost')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='slow_breath', parts=('slow_breath', 'acid_made', 'fast_breath', 'acid_lost')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


def ph(gas, base):
    """Henderson and Hasselbalch: 0.03 mmol of gas dissolves for each mmHg."""
    return 6.1 + math.log10(base / (0.03 * gas))


def paper():
    """Buffering power outside cells: hydrogencarbonate in an open system leaves the others behind."""
    held = lambda p: 0.03 * 40 * 10 ** (p - 6.1)            # gas kept at 40 mmHg by the lungs
    step = 1e-4
    hydrogencarbonate = (held(7.4 + step) - held(7.4)) / step
    total_phosphate = 1.2
    ratio = lambda p: total_phosphate / (1 + 10 ** (6.8 - p))
    phosphate = (ratio(7.4 + step) - ratio(7.4)) / step
    power = {"ก": phosphate, "ข": hydrogencarbonate, "ง": 5.0}      # plasma protein, about 5 mmol/L for each pH unit
    return [max(power, key=power.get)]


PARAMS = {"case": 'slow_breath', "parts": ('slow_breath', 'acid_made', 'fast_breath', 'acid_lost')}
VARIANTS = [{"case": c, "parts": ('fast_breath', 'slow_breath', 'acid_lost', 'acid_made')} for c in PICTURE if c != 'slow_breath']
ANSWER = solve(**PARAMS)
