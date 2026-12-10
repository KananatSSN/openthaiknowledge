"""ข้อ 8 — the fence runs 13 + 22.1 + 13 m; the widest equal spacing dividing 130 and 221 dm is 13 dm, giving 10 + 17 + 10 gaps and
38 posts.

The answer is the posts. Lengths are in decimetres. ``check`` tries spacings."""

PARAMS = {'w': 130, 'ln': 221}
ANSWER = 38
VARIANTS = [{'ln': 260}, {'w': 120, 'ln': 200}, {'w': 91, 'ln': 143}]


def solve(w=130, ln=221):
    import math
    g = math.gcd(w, ln)
    return (2 * w + ln) // g + 1


def check(w=130, ln=221):
    g = max(s for s in range(1, min(w, ln) + 1) if w % s == 0 and ln % s == 0)
    posts = {(0, y) for y in range(0, w + 1, g)} | {(x, w) for x in range(0, ln + 1, g)} | {(ln, y) for y in range(0, w + 1, g)}
    return len(posts)
