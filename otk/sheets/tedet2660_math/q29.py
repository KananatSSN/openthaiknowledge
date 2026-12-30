"""ข้อ 29 — Only Dos is reached in 15 minutes by all three: 15, 12 and 12. The answer is the option number.

``check`` walks minute by minute; e is the 5 minutes before the busy time and o lists the places."""
PARAMS = {'e': 5, 'o': ('siete', 'julio', 'nueve', 'dos', 'todo')}
ANSWER = 4
VARIANTS = [{'e': 5, 'o': ('siete', 'dos', 'nueve', 'julio', 'todo')}]


PLAIN = ('uno A 2', 'A una 5', 'una tres 6', 'tres trio 3', 'uno diez 5', 'una siete 3', 'tres granada 3', 'julio granada 4',
         'trio C 5', 'diez las 2', 'las del 3', 'del dos 7', 'nueve dos 3', 'dos todo 5', 'diez primero 8', 'primero B 2',
         'B todo 7', 'todo los 7', 'C los 8')
BUSY = ('A las 5', 'del B 5', 'siete julio 2', 'julio nueve 2', 'nueve C 7')
ROADS = [tuple(t.split()[:2]) + (int(t.split()[2]), t in BUSY) for t in PLAIN + BUSY]
ROADS += [(b, a, w, s) for a, b, w, s in ROADS]


def solve(e=5, o=('siete', 'julio', 'nueve', 'dos', 'todo')):
    def arrive(home):
        time = {home: 0}
        for _ in range(20):
            for a, b, w, slow in ROADS:
                if a in time:
                    t = time[a]
                    free = max(0, e - t) if slow else w
                    time[b] = min(time.get(b, 999), t + min(w, free) + 2 * max(0, w - free))
        return time
    homes = [arrive(h) for h in 'ABC']
    fit = [k for k, x in enumerate(o, 1) if all(t[x] <= 15 for t in homes)]
    return fit[0] if len(fit) == 1 else None


def check(e=5, o=('siete', 'julio', 'nueve', 'dos', 'todo')):
    def reached(home):
        seen, walking = {home}, {(b, 2 * w, slow) for a, b, w, slow in ROADS if a == home}
        for minute in range(15):
            there = set()
            moved = set()
            for b, left, slow in walking:
                left -= 1 if slow and minute >= e else 2
                if left <= 0:
                    there.add(b)
                else:
                    moved.add((b, left, slow))
            for x in there - seen:
                moved |= {(b, 2 * w, slow) for a, b, w, slow in ROADS if a == x}
            seen |= there
            walking = moved
        return seen
    fit = reached('A') & reached('B') & reached('C') & set(o)
    return o.index(fit.pop()) + 1 if len(fit) == 1 else None

