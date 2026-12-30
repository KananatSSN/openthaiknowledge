"""Knowledge claims for the TEDET mathematics papers of ป.3 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.3 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p3.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.stacked-blocks-volume entrance.place-value-digit-values entrance.mixed-operations
        entrance.compare-large-numbers entrance.solve-linear-equation entrance.mixed-operations
        entrance.unit-length-counting entrance.large-add-sub entrance.unit-length-counting
        entrance.unit-length-counting entrance.solve-linear-equation entrance.pictograph-reading
        entrance.place-value-digit-values entrance.solve-linear-equation entrance.mixed-operations
        entrance.calendar-weekday entrance.paper-folding entrance.cryptarithm-digits
        entrance.number-triple-conditions entrance.square-rectangle-area entrance.inequality-bounds
        entrance.distinct-digit-numbers entrance.inequality-bounds entrance.small-integer-system
        entrance.unit-length-counting entrance.paper-folding entrance.arithmetic-pattern-term
        entrance.decode-from-examples entrance.count-triangles-figure entrance.arithmetic-pattern-term''',
    '2558': '''
        entrance.mixed-operations entrance.large-add-sub entrance.wire-shapes-perimeter entrance.large-add-sub
        entrance.mixed-operations entrance.count-triangles-figure entrance.mixed-operations
        entrance.unit-length-counting entrance.mixed-operations entrance.inequality-bounds
        entrance.wire-shapes-perimeter entrance.clock-elapsed-time entrance.digit-condition-casework
        entrance.distinct-digit-numbers entrance.solve-linear-equation entrance.solve-linear-equation
        entrance.cryptarithm-digits entrance.legs-count-equation entrance.table-reading
        entrance.place-value-digit-values entrance.wire-shapes-perimeter entrance.mixed-operations
        entrance.digit-condition-casework entrance.count-triangles-figure entrance.arithmetic-table-entry
        entrance.small-integer-system entrance.overlap-outline entrance.defined-operation
        entrance.figure-pattern-count entrance.digit-condition-casework''',
    '2559': '''
        entrance.mixed-operations entrance.inequality-bounds entrance.distinct-digit-numbers
        entrance.arithmetic-pattern-term entrance.mixed-operations entrance.mixed-operations
        entrance.unit-length-counting entrance.arithmetic-table-entry entrance.unit-length-counting
        entrance.weight-relations entrance.scoring-equation entrance.digit-condition-casework
        entrance.chart-two-series entrance.grid-pattern-relation entrance.cryptarithm-digits
        entrance.symbol-grid-equations entrance.figure-pattern-count entrance.number-triple-conditions
        entrance.board-move-count entrance.distinct-digit-numbers entrance.overlap-outline
        entrance.shortest-route-network entrance.multiplier-pattern-terms entrance.views-surface-area
        entrance.row-pattern-position entrance.magic-square entrance.multiplier-pattern-terms
        entrance.overlap-outline entrance.shortest-route-network entrance.program-flow-steps''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.3 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
