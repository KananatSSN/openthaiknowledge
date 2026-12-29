"""ข้อ 25 — The ranges are 30 and 28, the mode of the room is 52 (four times) and Q₁ is the 5th weight, 44: all three hold.

The answer lists the correct statements. ``check`` sorts the weights."""
import statistics

PARAMS = {'boys': (40, 44, 52, 52, 54, 60, 66, 68), 'girls': (37, 39, 43, 47, 47, 47, 50, 52, 52, 60, 67)}
ANSWER = 'ก, ข, ค'
VARIANTS = [{'boys': (40, 44, 52, 52, 54, 60, 66, 69)}, {'boys': (40, 45, 52, 53, 54, 60, 66, 68)},
            {'girls': (37, 39, 43, 47, 47, 47, 50, 52, 52, 60, 66)}]


def solve(boys=(40, 44, 52, 52, 54, 60, 66, 68), girls=(37, 39, 43, 47, 47, 47, 50, 52, 52, 60, 67)):
    room = boys + girls
    assert len(room) == 19                       # Q₁ stands at place (19 + 1)/4 = 5
    counts = {w: room.count(w) for w in room}
    return ', '.join(k for k, t in (
        ('ก', max(girls) - min(girls) - (max(boys) - min(boys)) == 2),
        ('ข', all(counts.get(52, 0) > c for w, c in counts.items() if w != 52)),
        ('ค', sum(w < 44 for w in room) < 5 <= sum(w <= 44 for w in room))) if t)


def check(boys=(40, 44, 52, 52, 54, 60, 66, 68), girls=(37, 39, 43, 47, 47, 47, 50, 52, 52, 60, 67)):
    room = sorted(boys + girls)
    b, g = sorted(boys), sorted(girls)
    return ', '.join(k for k, t in (('ก', (g[-1] - g[0]) - (b[-1] - b[0]) == 2),
                                    ('ข', statistics.multimode(room) == [52]),
                                    ('ค', statistics.quantiles(room, n=4)[0] == 44)) if t)
