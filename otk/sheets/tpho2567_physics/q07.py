"""Theory 1 f: อิมพัลส์ที่อนุภาคถ่ายให้ลูกสูบ. Numerical adaptation; source model assumptions stated in sheet metadata."""



def solve(particle_mass=4.65e-26, incident=500.0, piston=2.0):
    return 2 * particle_mass * (incident - piston)


def check(particle_mass=4.65e-26, incident=500.0, piston=2.0):
    # Relative kinetic energy and momentum give reduced-mass transfer.
    wall_mass = particle_mass * 1e9
    reduced = particle_mass * wall_mass / (particle_mass + wall_mass)
    return 2 * reduced * (incident - piston)


PARAMS = {"particle_mass": 4.65e-26, "incident": 500.0, "piston": 2.0}
VARIANTS = [
    {"particle_mass": 3.255e-26, "incident": 500.0, "piston": 2.0},
    {"particle_mass": 6.045e-26, "incident": 500.0, "piston": 2.0},
    {"particle_mass": 7.905e-26, "incident": 500.0, "piston": 2.0},
]
TOL = 1e-06
ANSWER = 4.6314e-23
