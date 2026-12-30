"""ข้อ 1 — Only A and D pass 100 million, and D is larger. The answer is the option number.

``check`` compares the written numbers; v lists the views."""
PARAMS = {'v': (179554355, 21547264, 24344535, 184543544, 44243546)}
ANSWER = 4
VARIANTS = [{'v': (189554355, 21547264, 24344535, 184543544, 44243546)}]


def solve(v=(179554355, 21547264, 24344535, 184543544, 44243546)):
    return v.index(max(v)) + 1


def check(v=(179554355, 21547264, 24344535, 184543544, 44243546)):
    text = [f'{x:012d}' for x in v]
    return next(k for k, t in enumerate(text, 1) if all(t >= other for other in text))

