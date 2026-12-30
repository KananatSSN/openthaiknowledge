"""ข้อ 19 — 95 of the 120 songs: 19/24.

``check`` takes the other kind away; n is the number of international songs."""
PARAMS = {'n': 25}
ANSWER = 0.7916666666666666
TOL = 1e-09
VARIANTS = [{'n': 5}]


def solve(n=25):
    return 95 / (95 + n)


def check(n=25):
    songs = 'L' * 45 + 'P' * 50 + 'S' * n
    return 1 - songs.count('S') / len(songs)

