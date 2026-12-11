"""ข้อ 25 — odd k: 1 + 3 + … + 39 = 20² = 400; even k: 2(2 + 4 + … + 40) = 2·420 = 840. Total 1240.

aₖ = u·k for odd k and v·k for even k, summed to N. ``check`` adds term by term."""

PARAMS = {'N': 40, 'u': 1, 'v': 2}
ANSWER = 1240
VARIANTS = [{'N': 41}, {'N': 10, 'u': 3, 'v': 1}, {'N': 7, 'v': 5}]


def solve(N=40, u=1, v=2):
    o, e = (N + 1) // 2, N // 2
    return u * o * o + v * e * (e + 1)


def check(N=40, u=1, v=2):
    return sum(u * k if k % 2 else v * k for k in range(1, N + 1))
