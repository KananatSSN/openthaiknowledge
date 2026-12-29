"""Q54: root hairs grow from the protoderm, a primary meristem, so ค does not match."""

PICTURE = {
    'hair': 'root_hair',
    'second': 'cork',
    'gas': 'guard_cells',
    'branch': 'pericycle',
}
# structure: (tissue it grows from, where)
FACTS = {
    'guard_cells': ('protoderm', 'leaf'),
    'root_hair': ('protoderm', 'root'),
    'pericycle': ('procambium', 'root'),
    'cork': ('cork cambium', 'bark'),
}
WANTED = {
    'hair': lambda f: f == ("protoderm", "root"),
    'second': lambda f: f[0] == "cork cambium",
    'gas': lambda f: f == ("protoderm", "leaf"),
    'branch': lambda f: f[0] == "procambium",
}


def solve(case='hair', parts=('guard_cells', 'root_hair', 'pericycle', 'cork')):
    return "ABCD"[parts.index(PICTURE[case])]


def check(case='hair', parts=('guard_cells', 'root_hair', 'pericycle', 'cork')):
    found = [mark for mark, part in zip("ABCD", parts) if WANTED[case](FACTS[part])]
    return found[0] if len(found) == 1 else None


PARAMS = {"case": 'hair', "parts": ('guard_cells', 'root_hair', 'pericycle', 'cork')}
VARIANTS = [{"case": c, "parts": ('pericycle', 'guard_cells', 'cork', 'root_hair')} for c in PICTURE if c != 'hair']
ANSWER = solve(**PARAMS)
