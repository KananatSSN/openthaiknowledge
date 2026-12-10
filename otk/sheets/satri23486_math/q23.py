"""ข้อ 23 — everyone starts together, so the longest job (worker 2: 3:56 + 7:20 + 2:48 = 14:04) sets the start; the food must be ready
by 08:36 − 1:47 = 06:49, so the latest start is 16:45 the day before (option 2).

The answer is the start time in minutes after midnight. ``check`` steps backwards minute by minute."""

PARAMS = {'jobs': ((806, 37), (236, 440, 168), (276, 409, 149)), 'deliver': 107, 'arrive': 516}
ANSWER = 1005
VARIANTS = [{'deliver': 120}, {'arrive': 600}, {'jobs': ((806, 37), (236, 400, 168), (276, 409, 149))}]
NOTE = 'Times are minutes after midnight; 1005 is 16:45.'


def solve(jobs=((806, 37), (236, 440, 168), (276, 409, 149)), deliver=107, arrive=516):
    longest = max(sum(j) for j in jobs)
    return (arrive - deliver - longest) % (24 * 60)


def check(jobs=((806, 37), (236, 440, 168), (276, 409, 149)), deliver=107, arrive=516):
    t = arrive
    for _ in range(deliver):
        t -= 1
    for _ in range(max(sum(j) for j in jobs)):
        t -= 1
    return t % 1440
