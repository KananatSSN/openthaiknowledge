"""ข้อ 2 — two different cards from 1, 3, 7, 9 make 12 numbers; the primes are 13, 17, 19, 31, 37, 71, 73, 79 and 97: 9.

The answer is the count. ``check`` uses a sieve."""

PARAMS = {'cards': (1, 3, 7, 9)}
ANSWER = 9
VARIANTS = [{'cards': (1, 2, 3, 7)}, {'cards': (3, 7, 9)}, {'cards': (1, 3, 5, 7, 9)}]


def solve(cards=(1, 3, 7, 9)):
    isp = lambda n: n > 1 and all(n % q for q in range(2, int(n ** 0.5) + 1))
    return sum(1 for a in cards for b in cards if a != b and isp(10 * a + b))


def check(cards=(1, 3, 7, 9)):
    from itertools import permutations
    sieve = [False, False] + [True] * 98
    for p in range(2, 100):
        if sieve[p]:
            for m in range(p * p, 100, p):
                sieve[m] = False
    return sum(1 for a, b in permutations(cards, 2) if sieve[10 * a + b])
