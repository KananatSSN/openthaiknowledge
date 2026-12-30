"""ข้อ 8 — 14 − 9.

``check`` pairs a sunny day with a cloudy day; w is the weather of the 30 days (S sun, C cloud, R rain)."""
PARAMS = {'w': 'SSSCCSSCRRRCSSRCSSCRCSSRCSSSCR'}
ANSWER = 5
VARIANTS = [{'w': 'SSSCCSSCRRRCSSRCSSCRCSSRSSSSCR'}]


def solve(w='SSSCCSSCRRRCSSRCSSCRCSSRCSSSCR'):
    return w.count('S') - w.count('C')


def check(w='SSSCCSSCRRRCSSRCSSCRCSSRCSSSCR'):
    assert len(w) == 30
    sunny = [d for d, ch in enumerate(w) if ch == 'S']
    cloudy = [d for d, ch in enumerate(w) if ch == 'C']
    while cloudy:
        sunny.pop()
        cloudy.pop()
    return len(sunny)

