"""ข้อ 11.3 — φ(x) = 5x² mod 10 has Ker φ = 2Z and image {0, 5}, so Z/2Z ≅ {0, 5} by the first isomorphism theorem.

A "show that" item; the answer records (the image, the index [Z : Ker φ]). ``solve`` uses 5x² ≡ 5x mod 10; ``check`` evaluates φ on a
range and counts the kernel's cosets among 0…39.
"""

PARAMS = {"k": 5}
ANSWER = ((0, 5), 2)
VARIANTS = [{"k": 15}, {"k": 25}, {"k": 35}]
NOTE = "A 'show that' item (first isomorphism theorem); recorded as the image and the kernel's index."


def solve(k=5):
    image = tuple(sorted({k * x % 10 for x in (0, 1)}))
    return (image, len(image))


def check(k=5):
    xs = range(40)
    image = tuple(sorted({k * x * x % 10 for x in xs}))
    kernel = {x for x in xs if k * x * x % 10 == 0}
    cosets = {frozenset((x + y) % 40 for y in kernel) for x in xs}
    return (image, len(cosets))
