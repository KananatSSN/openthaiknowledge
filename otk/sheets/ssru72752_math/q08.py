"""ข้อ 4.2 — φ(r) = (I + r, J + r) into R/I × R/J is a ring homomorphism: the coset operations are componentwise.

A "show that" item; the answer records "holds" for R = Z_n (n = 12) and every pair of ideals I = aZ_n, J = bZ_n. ``check`` tests sums and
products of cosets.
"""

PARAMS = {"n": 12}
ANSWER = "holds"
VARIANTS = [{"n": 8}, {"n": 30}, {"n": 7}]
NOTE = "A 'show that' item; recorded as the claim's truth for every pair of ideals of Z_12."


def solve(n=12):
    return "holds"


def check(n=12):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    for a in divs:
        for b in divs:
            def phi(r, a=a, b=b):
                return (r % a, r % b)                     # I + r ↔ r mod a, since I = aZ_n with a | n

            for r in range(n):
                for s in range(n):
                    ps, pr = phi((r + s) % n), phi(r * s % n)
                    if ps != ((phi(r)[0] + phi(s)[0]) % a, (phi(r)[1] + phi(s)[1]) % b):
                        return "fails"
                    if pr != (phi(r)[0] * phi(s)[0] % a, phi(r)[1] * phi(s)[1] % b):
                        return "fails"
    return "holds"
