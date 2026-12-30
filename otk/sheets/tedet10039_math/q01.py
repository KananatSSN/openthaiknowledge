"""ข้อ 1 — Equal sides and right angles. The answer is the option number.

``check`` looks for the shape that must have all three properties; o lists the shapes."""
PARAMS = {'o': ['trapezium', 'parallelogram', 'rhombus', 'rectangle', 'square']}
ANSWER = 5
VARIANTS = [{'o': ['parallelogram', 'rhombus', 'rectangle', 'square', 'trapezium']}]


def solve(o=['trapezium', 'parallelogram', 'rhombus', 'rectangle', 'square']):
    return o.index('square') + 1


def check(o=['trapezium', 'parallelogram', 'rhombus', 'rectangle', 'square']):
    always = {'trapezium': set(), 'parallelogram': {'parallel'}, 'rhombus': {'parallel', 'equal'}, 'rectangle': {'parallel', 'right'}, 'square': {'parallel', 'equal', 'right'}}
    return next(k for k, x in enumerate(o, 1) if len(always[x]) == 3)

