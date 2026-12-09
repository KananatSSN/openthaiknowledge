"""ข้อ 14.3 — φ(x) = 7x³ mod 21 has kernel 3Z and image {0, 7, 14}: Z/3Z ≅ {0, 7, 14} by the first ring isomorphism theorem.

A "show that" item; the answer records (the image, the kernel's index). ``solve`` uses 7x³ ≡ 7x (mod 21); ``check`` evaluates φ and counts
the kernel's cosets among 0…62.
"""

PARAMS = {"k": 7}
ANSWER = ((0, 7, 14), 3)
VARIANTS = [{"k": 14}, {"k": 0}, {"k": 35}]
NOTE = "A 'show that' item (first isomorphism theorem); recorded as the image and the kernel's index."


def solve(k=7):
    image = tuple(sorted({k * x % 21 for x in range(21)}))
    return (image, len(image))


def check(k=7):
    xs = range(63)
    image = tuple(sorted({k * x ** 3 % 21 for x in xs}))
    kernel = {x for x in xs if k * x ** 3 % 21 == 0}
    return (image, len({frozenset((x + y) % 63 for y in kernel) for x in xs}))
