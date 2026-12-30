"""ข้อ 1 — 71 × 71 = 5,041. The answer is the option number.

``check`` adds up the rows; o lists the factors."""
PARAMS = {'o': [[75, 67], [74, 68], [73, 69], [72, 70], [71, 71]]}
ANSWER = 5
VARIANTS = [{'o': [[74, 68], [73, 69], [72, 70], [71, 71], [75, 67]]}]


def solve(o=[[75, 67], [74, 68], [73, 69], [72, 70], [71, 71]]):
    return next(k for k, (a, b) in enumerate(o, 1) if a * b > 5040)


def check(o=[[75, 67], [74, 68], [73, 69], [72, 70], [71, 71]]):
    fits = [k for k, (a, b) in enumerate(o, 1) if sum([a] * b) > 5040]
    return fits[0] if len(fits) == 1 else None

