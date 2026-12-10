"""Lab 1: divider of 20 equal resistors across V_AB; V_iB = V_AB (20 - i)/20. Volts."""


def solve(v_ab=3.28, i=10, resistor=148.5):
    return v_ab * (20 - i) / 20


def check(v_ab=3.28, i=10, resistor=148.5):
    # Kirchhoff: one current through the chain, then the drop over R_(i+1)..R_20.
    current = v_ab / (20 * resistor)
    return current * sum(resistor for _ in range(i + 1, 21))


PARAMS = {"v_ab": 3.28, "i": 10, "resistor": 148.5}
VARIANTS = [{"v_ab": 3.31, "i": 4, "resistor": 150.0}, {"v_ab": 3.10, "i": 17, "resistor": 100.0}, {"v_ab": 2.95, "i": 7, "resistor": 220.0}]
TOL = 1e-9
ANSWER = solve(**PARAMS)
