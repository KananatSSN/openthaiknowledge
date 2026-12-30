"""Knowledge claims for the PAT 1 topic collections ``23528`` and ``23529`` (re-runnable, idempotent).

``mathematics/level/upper-secondary/23528-PAT1-92.pdf`` (exponentials and logarithms) and ``23529-PAT1-44.pdf`` (sets):
the 12 items of sittings that are not in the bank as papers, claimed by their exam tag
``PAT1 รวมตามหัวข้อ (topic/number in the collection)``; no new units.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_pat1_topics.py``
"""
from sheet_digestion_pat1_wave1 import apply

# topic in the tag -> number in the collection -> unit(s) without ``math.``
OWN = {
    'ฟังก์ชันเอกซ์โพเนนเชียลและลอการิทึม': {
        1: 'expeq.same-base', 2: 'log.basics', 3: 'power.laws', 4: 'log.basics',
        88: 'function.exponential-models+function.monotonic', 89: 'log.basics+function.transformations',
        90: 'function.exponential-models', 92: 'log.basics',
    },
    'เซต': {
        1: 'set.basics', 2: 'set.basics', 3: 'set.operations', 44: 'set.operations+abs.inequality',
    },
}

if __name__ == '__main__':
    apply([('math.' + uid, f'PAT1 รวมตามหัวข้อ ({topic}/{n})') for topic, units in OWN.items()
           for n, joined in units.items() for uid in joined.split('+')], {}, {}, {})
