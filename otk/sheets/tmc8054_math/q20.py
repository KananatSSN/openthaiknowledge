"""ข้อ 20 — It rained on 13 − 7 = 6 mornings and 13 − 12 = 1 afternoon, never both on one day: 13 − 7 = 6 days without rain.

``check`` searches the weather of all days; days, clear mornings and clear afternoons are the parameters."""
PARAMS = {'days': 13, 'mornings': 7, 'afternoons': 12}
ANSWER = 6
VARIANTS = [{'days': 9, 'mornings': 6, 'afternoons': 5}]


def solve(days=13, mornings=7, afternoons=12):
    return days - (days - mornings) - (days - afternoons)


def check(days=13, mornings=7, afternoons=12):
    # states: (clear mornings, clear afternoons, dry days, rain yesterday afternoon)
    states = {(0, 0, 0, False)}
    for _ in range(days):
        new = set()
        for m, a, dry, before in states:
            new.add((m + 1, a + 1, dry + 1, False))
            new.add((m + 1, a, dry, True))
            if not before:
                new.add((m, a + 1, dry, False))
        states = new
    found = {dry for m, a, dry, _ in states if m == mornings and a == afternoons}
    return found.pop() if len(found) == 1 else None

