"""Theory 1 d: piston time per cycle, 2 (V_c - V_a)/(A v). Volumes cm3, area cm2, speed cm/s."""


def solve(v_a=100.0, v_b=300.0, v_c=900.0, area=10.0, speed=20.0):
    return 2 * (v_c - v_a) / (area * speed)


def check(v_a=100.0, v_b=300.0, v_c=900.0, area=10.0, speed=20.0):
    # V_c/V_d = V_b/V_a for a Carnot cycle; add the four strokes one by one.
    v_d = v_a * v_c / v_b
    path = [v_a, v_b, v_c, v_d, v_a]
    travel = sum(abs(b - a) / area for a, b in zip(path, path[1:]))
    return travel / speed


PARAMS = {"v_a": 100.0, "v_b": 300.0, "v_c": 900.0, "area": 10.0, "speed": 20.0}
VARIANTS = [
    {"v_a": 50.0, "v_b": 200.0, "v_c": 500.0, "area": 5.0, "speed": 10.0},
    {"v_a": 200.0, "v_b": 400.0, "v_c": 1500.0, "area": 20.0, "speed": 25.0},
    {"v_a": 80.0, "v_b": 160.0, "v_c": 640.0, "area": 8.0, "speed": 40.0},
]
TOL = 1e-9
ANSWER = solve(**PARAMS)
