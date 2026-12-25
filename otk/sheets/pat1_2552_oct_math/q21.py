"""ข้อ 21 — x and 2x are never both in A or both out. 1 is in, ½ out, ¼ in, ⅛ out, 1/16 in, 1/32 out: choice 3.

``dens`` are the denominators in the choices. The answer lists the members. ``check`` applies the rule step by step."""
PARAMS = {'dens': (2, 8, 16, 32)}
ANSWER = (3,)
VARIANTS = [{'dens': (2, 4, 8, 16)}, {'dens': (4, 64, 256, 1024)}, {'dens': (512, 1024, 2048, 4096)}]


def solve(dens):
    return tuple(i for i, d in enumerate(dens, 1) if (d.bit_length() - 1) % 2 == 0)


def check(dens):
    def member(d):                                        # is 1/d in A?
        return True if d == 1 else not member(d // 2)
    return tuple(i for i, d in enumerate(dens, 1) if member(d))
