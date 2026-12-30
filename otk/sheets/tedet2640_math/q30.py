"""ข้อ 30 — The second, third, fourth and fifth.

``check`` asks which true statements fail for other timetables with the same hours; w is the week (T Thai, M maths, E English, P sports, A art, S science)."""
PARAMS = {'w': ('TMEE', 'TPMAA', 'SMEP', 'EMST', 'SMEPT')}
ANSWER = 4
VARIANTS = [{'w': ('TMEA', 'TPMAE', 'SMEP', 'EMST', 'SMEPT')}]


def solve(w=('TMEE', 'TPMAA', 'SMEP', 'EMST', 'SMEPT')):
    return (['TM' in d for d in w] == [True] + [False] * 4) + any(d.count('E') == 2 for d in w) + ('E' not in w[1]) + (sum('T' in d and 'M' in d for d in w) == 4)


def check(w=('TMEE', 'TPMAA', 'SMEP', 'EMST', 'SMEPT')):
    def told(week):
        hours = ''.join(week)
        after = [k for k, d in enumerate(week) if 'TM' in d]
        return [hours.count('T') == 4, after == [0], max(d.count('E') for d in week) == 2,
                week[1].count('E') == 0, len([d for d in week if set('TM') <= set(d)]) == 4, len(hours) == 22]
    others = []
    for shift in range(22):
        line = ''.join(w)[shift:] + ''.join(w)[:shift]
        cut = [0, 4, 9, 13, 17, 22]
        others.append(told([line[a:b] for a, b in zip(cut, cut[1:])]))
    return sum(v and not all(t[k] for t in others) for k, v in enumerate(told(w)))
