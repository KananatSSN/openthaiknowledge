"""Theory 1 f: อัตราเร็วสะท้อนจากลูกสูบหนักที่เคลื่อนที่. Numerical adaptation; source model assumptions stated in sheet metadata."""



def solve(incident=500.0, piston=2.0):
    return incident - 2 * piston


def check(incident=500.0, piston=2.0):
    # Exact elastic collision at a finite but very large mass ratio.
    particle_mass = 1.0
    wall_mass = 1e9
    momentum = particle_mass * incident + wall_mass * piston
    # Relative velocity reverses: v_particle-v_wall=-(u-v).
    wall_final = (momentum + particle_mass * (incident - piston)) / (wall_mass + particle_mass)
    particle_final = wall_final - (incident - piston)
    return -particle_final


PARAMS = {"incident": 500.0, "piston": 2.0}
VARIANTS = [
    {"incident": 350.0, "piston": 2.0},
    {"incident": 650.0, "piston": 2.0},
    {"incident": 850.0, "piston": 2.0},
]
TOL = 1e-06
ANSWER = 496.0
