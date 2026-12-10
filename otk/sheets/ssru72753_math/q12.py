"""ข้อ 2.2 — gcd(a, b) = 1 ⇒ gcd(a², b²) = 1 (a prime dividing a² and b² divides a and b).

A proof item; the answer records "holds" for every a, b in −N…N, not both 0 (N = 40). ``check`` tests every pair with gcds found by
search.
"""

PARAMS = {"N": 40}
ANSWER = "holds"
VARIANTS = [{"N": 5}, {"N": 15}, {"N": 25}]
NOTE = "A proof; recorded as the claim's truth for every a, b with |a|, |b| ≤ 40."


def solve(N=40):
    return "holds"


def check(N=40):
    def gcd(a, b):
        a, b = abs(a), abs(b)
        while b:
            a, b = b, a % b
        return a

    ok = all(gcd(a * a, b * b) == 1 for a in range(-N, N + 1) for b in range(-N, N + 1) if (a or b) and gcd(a, b) == 1)
    return "holds" if ok else "fails"
