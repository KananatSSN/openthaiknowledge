"""ข้อ 21 — From 36 to 45 in steps of 2 and 1: four men and one woman.

``check`` builds the shortest chain of sizes; e is the 45."""
PARAMS = {'e': 45}
ANSWER = 5
VARIANTS = [{'e': 49}]


def solve(e=45):
    return -(-(e - 36) // 2)


def check(e=45):
    # the right shoe 36 is left, so somebody took the left 36 and needs the right 37 or 38, and so on up to the left shoe e
    sizes, people = {36}, 0
    while e not in sizes:
        sizes = {v + s for v in sizes for s in (1, 2)}
        people += 1
    return people

