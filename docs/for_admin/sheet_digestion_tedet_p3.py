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
    '2562 All Star': '''
        entrance.clock-elapsed-time entrance.small-integer-system entrance.magic-square
        entrance.arithmetic-table-entry entrance.cryptarithm-digits entrance.mixed-operations entrance.scale-reading
        entrance.logic-deduction entrance.pouring-shares entrance.defined-operation entrance.count-triangles-figure
        entrance.arithmetic-pattern-term entrance.ceiling-division-units entrance.small-integer-system
        entrance.digit-condition-casework entrance.count-triangles-figure entrance.counting-arrangements
        entrance.figure-pattern-count entrance.round-robin-points entrance.views-surface-area
        entrance.unit-length-counting entrance.figure-pattern-count entrance.count-triangles-figure
        entrance.distinct-digit-numbers entrance.program-flow-steps entrance.counting-arrangements
        entrance.taxicab-distance entrance.scoring-equation entrance.digit-condition-casework
        entrance.route-count-bridges''',
    '2568': '''
        entrance.mixed-operations entrance.square-rectangle-area entrance.large-add-sub entrance.mixed-operations
        entrance.clock-elapsed-time entrance.mixed-operations entrance.shape-names-sides entrance.flip-figures
        entrance.stacked-blocks-volume entrance.pictograph-reading entrance.chart-two-series
        entrance.calendar-weekday entrance.calendar-weekday entrance.table-reading entrance.capacity-compare
        entrance.paper-folding entrance.solid-lines-planes entrance.pictograph-reading
        entrance.fraction-order-of-operations entrance.symbol-grid-equations entrance.overlap-outline
        entrance.row-pattern-position entrance.calendar-weekday entrance.program-flow-steps
        entrance.row-pattern-position entrance.logic-deduction entrance.row-pattern-position
        entrance.number-triple-conditions entrance.number-triple-conditions entrance.table-reading''',
    '2569': '''
        entrance.large-add-sub entrance.flip-figures entrance.block-fraction-sum entrance.clock-elapsed-time
        entrance.table-reading entrance.figure-pattern-count entrance.shape-names-sides
        entrance.unit-length-counting entrance.grid-pattern-relation entrance.inequality-bounds
        entrance.flip-figures entrance.mirror-completed-figure entrance.arithmetic-table-entry
        entrance.overlap-outline entrance.block-fraction-sum entrance.fraction-order-of-operations
        entrance.clock-elapsed-time entrance.periodic-schedule-total entrance.small-integer-system
        entrance.pictograph-reading entrance.fraction-order-of-operations entrance.scoring-equation
        entrance.clock-elapsed-time entrance.weight-relations entrance.logic-deduction entrance.unit-length-counting
        entrance.scoring-equation entrance.figure-pattern-count entrance.symbol-grid-equations
        entrance.tile-shape-enumeration''',
    '2560': '''
        entrance.remainder-conditions entrance.row-pattern-position entrance.digit-condition-casework
        entrance.capacity-compare entrance.chart-two-series entrance.work-backwards-money
        entrance.row-pattern-position entrance.flip-figures entrance.stacked-blocks-volume
        entrance.coin-change-count entrance.digit-condition-casework entrance.shape-names-sides
        entrance.magic-square entrance.weight-relations entrance.clock-hands entrance.calendar-weekday
        entrance.count-squares-figure entrance.mirrored-clock-time entrance.mirror-completed-figure
        entrance.large-add-sub entrance.small-integer-system entrance.weight-relations entrance.figure-pattern-count
        entrance.overlap-outline entrance.range-count-multiples entrance.digit-condition-casework
        entrance.paper-folding entrance.board-move-count entrance.small-integer-system
        entrance.counting-arrangements''',
    '2561': '''
        entrance.rate-over-time entrance.weight-relations entrance.views-surface-area entrance.integer-part-division
        entrance.magic-square entrance.pictograph-reading entrance.calendar-weekday entrance.clock-elapsed-time
        entrance.inequality-bounds entrance.map-directions entrance.capacity-compare entrance.markup-then-discount
        entrance.digit-condition-casework entrance.unit-length-counting entrance.logic-deduction
        entrance.large-add-sub entrance.tile-shape-enumeration entrance.small-integer-system
        entrance.digit-condition-casework entrance.chart-two-series entrance.work-backwards-money
        entrance.remainder-conditions entrance.tile-shape-enumeration entrance.figure-pattern-count
        entrance.calendar-weekday entrance.coin-change-count entrance.unit-length-counting entrance.logic-deduction
        entrance.weight-relations entrance.overlap-outline''',
    '2562 All Thailand': '''
        entrance.order-of-operations-nested entrance.clock-elapsed-time entrance.solve-linear-equation
        entrance.clock-elapsed-time entrance.large-add-sub entrance.scale-reading entrance.rate-over-time
        entrance.wire-shapes-perimeter entrance.small-integer-system entrance.unit-length-counting
        entrance.capacity-compare entrance.row-pattern-position entrance.pictograph-reading entrance.table-reading
        entrance.chart-two-series entrance.row-pattern-position entrance.unit-length-counting
        entrance.digit-condition-casework entrance.arithmetic-pattern-term entrance.overlap-outline
        entrance.flip-figures entrance.route-count-bridges entrance.digit-triple-count entrance.table-reading
        entrance.arithmetic-sum entrance.program-flow-steps entrance.logic-deduction entrance.venn-region-counts
        entrance.digit-condition-casework entrance.decode-from-examples''',
    '2563': '''
        entrance.solve-linear-equation entrance.pictograph-reading entrance.small-integer-system
        entrance.clock-elapsed-time entrance.shape-names-sides entrance.queue-position-count
        entrance.range-count-multiples entrance.large-add-sub entrance.coin-change-count
        entrance.remainder-conditions entrance.arithmetic-sum entrance.legs-count-equation
        entrance.clock-elapsed-time entrance.scoring-equation entrance.calendar-weekday entrance.table-reading
        entrance.best-buy-unit-price entrance.paper-folding entrance.count-triangles-figure
        entrance.cryptarithm-digits entrance.arithmetic-pattern-term entrance.magic-square
        entrance.counting-arrangements entrance.small-integer-system entrance.logic-deduction
        entrance.digit-condition-casework entrance.calendar-weekday entrance.shortest-route-network
        entrance.clock-hands entrance.digit-triple-count''',
    '2564': '''
        entrance.compare-large-numbers entrance.mirror-completed-figure entrance.unit-length-counting
        entrance.table-reading entrance.inequality-bounds entrance.mixed-operations entrance.rate-over-time
        entrance.clock-elapsed-time entrance.range-count-multiples entrance.table-reading
        entrance.cryptarithm-digits entrance.fraction-of-whole-equation entrance.digit-condition-casework
        entrance.inequality-bounds entrance.clock-elapsed-time entrance.overlap-outline entrance.large-add-sub
        entrance.inequality-bounds entrance.unit-length-counting entrance.place-value-digit-values
        entrance.pictograph-reading entrance.arithmetic-pattern-term entrance.clock-elapsed-time
        entrance.scoring-equation entrance.tile-shape-enumeration entrance.coin-change-count
        entrance.digit-condition-casework entrance.small-integer-system entrance.figure-pattern-count
        entrance.calendar-weekday''',
    '2565': '''
        entrance.weight-relations entrance.mirrored-clock-time entrance.table-reading entrance.unit-length-counting
        entrance.chart-two-series entrance.row-pattern-position entrance.fraction-of-whole-equation
        entrance.legs-count-equation entrance.clock-elapsed-time entrance.chart-two-series
        entrance.stacked-blocks-volume entrance.flip-figures entrance.rate-over-time entrance.capacity-compare
        entrance.number-triple-conditions entrance.clock-elapsed-time entrance.square-rectangle-area
        entrance.cryptarithm-digits entrance.arithmetic-pattern-term entrance.distinct-digit-numbers
        entrance.count-squares-figure entrance.tile-shape-enumeration entrance.rate-over-time
        entrance.weight-relations entrance.flip-figures entrance.decode-from-examples entrance.wire-shapes-perimeter
        entrance.scoring-equation entrance.work-backwards-money entrance.program-flow-steps''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.3 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
