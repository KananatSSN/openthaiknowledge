"""Knowledge claims for the TEDET mathematics papers of ป.4 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.4 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p4.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.place-value-digit-values entrance.mixed-operations entrance.mixed-operations entrance.large-add-sub
        entrance.polygon-diagonals-angle-sum entrance.mixed-operations entrance.arithmetic-pattern-term
        entrance.fraction-of-remainder entrance.clock-elapsed-time entrance.wire-shapes-perimeter
        entrance.triangle-angle-sum entrance.mixed-operations entrance.capacity-compare entrance.cryptarithm-digits
        entrance.shape-names-sides entrance.distinct-digit-numbers entrance.chart-two-series
        entrance.weight-relations entrance.small-integer-system entrance.angle-sum-straight-line
        entrance.square-rectangle-area entrance.figure-pattern-count entrance.rate-over-time entrance.gcd-spacing
        entrance.triangle-angle-sum entrance.remainder-conditions entrance.digit-condition-casework
        entrance.work-backwards-money entrance.count-triangles-figure entrance.row-pattern-position''',
    '2558': '''
        entrance.place-value-digit-values entrance.compare-large-numbers entrance.large-add-sub
        entrance.distinct-digit-numbers entrance.inequality-bounds entrance.mixed-operations
        entrance.mixed-operations entrance.unit-length-counting entrance.count-squares-figure
        entrance.clock-elapsed-time entrance.solve-linear-equation entrance.gcd-spacing
        entrance.polygon-diagonals-angle-sum entrance.square-rectangle-area entrance.remainder-conditions
        entrance.arithmetic-pattern-term entrance.polygon-diagonals-angle-sum entrance.clock-hands
        entrance.work-rate-people entrance.rate-over-time entrance.digit-condition-casework
        entrance.legs-count-equation entrance.remainder-conditions entrance.triangle-angle-sum
        entrance.train-passing entrance.count-triangles-figure entrance.clock-elapsed-time
        entrance.triangle-angle-sum entrance.fraction-of-whole-equation entrance.magic-square''',
    '2559': '''
        entrance.compare-large-numbers entrance.grid-pattern-relation entrance.calendar-weekday
        entrance.decode-from-examples entrance.board-move-count entrance.angle-sum-straight-line
        entrance.inequality-bounds entrance.chart-two-series entrance.defined-operation
        entrance.unit-length-counting entrance.row-pattern-position entrance.max-intersections
        entrance.arithmetic-sum entrance.latin-square-fill entrance.views-surface-area
        entrance.distinct-digit-numbers entrance.grid-pattern-relation entrance.logic-deduction
        entrance.wire-shapes-perimeter entrance.cryptarithm-digits entrance.small-integer-system
        entrance.ceiling-division-units entrance.paper-folding entrance.ceiling-division-units
        entrance.board-invariant entrance.meeting-speed-system entrance.flip-figures entrance.shortest-route-network
        entrance.parallel-tasks-time entrance.program-flow-steps''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.4 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
