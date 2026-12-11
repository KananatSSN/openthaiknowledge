"""ข้อ 19 — the light repeats สว่าง สว่าง มืด สว่าง มืด every 5 seconds; 97, 98, 99 fall at positions 2, 3, 4 of the cycle:
สว่าง มืด สว่าง.

The answer is the lights at the asked seconds ('on'/'off'). ``solve`` finds the shortest period of the
observed table; ``check`` extends the table second by second with that period."""

OBS = ('on', 'on', 'off', 'on', 'off', 'on', 'on', 'off', 'on', 'off', 'on', 'on')
PARAMS = {'obs': OBS, 'ask': (97, 98, 99)}
ANSWER = ('on', 'off', 'on')
VARIANTS = [{'ask': (100, 101, 102)}, {'ask': (50, 51, 53)},
            {'obs': ('on', 'off', 'off', 'on', 'off', 'off', 'on', 'off', 'off'), 'ask': (200, 201, 202)}]


def _period(obs):
    return next(p for p in range(1, len(obs)) if all(obs[i] == obs[i % p] for i in range(len(obs))))


def solve(obs=OBS, ask=(97, 98, 99)):
    p = _period(obs)
    return tuple(obs[(s - 1) % p] for s in ask)


def check(obs=OBS, ask=(97, 98, 99)):
    p = _period(obs)
    seq = list(obs)
    while len(seq) < max(ask):
        seq.append(seq[-p])
    return tuple(seq[s - 1] for s in ask)
