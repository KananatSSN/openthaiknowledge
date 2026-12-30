"""Knowledge claims for the TEDET mathematics papers of ป.6 (re-runnable, idempotent).

``mathematics/level/secondary-*/*-TEDET*.pdf``, claimed by their exam tag ``TEDET คณิตศาสตร์ ป.6 (year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_tedet_p6.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {}

# year of the test -> unit(s) of the items in order, without ``math.``
OWN = {
    '2557': '''
        entrance.place-value-digit-values entrance.fraction-order-of-operations entrance.triangle-angle-sum
        entrance.place-value-digit-values entrance.fraction-order-of-operations entrance.solid-net-folding
        entrance.mean-total-parts entrance.place-value-digit-values entrance.solid-lines-planes
        entrance.number-triple-conditions entrance.figure-pattern-count entrance.unit-length-counting
        entrance.fraction-of-whole-equation entrance.composite-squares-area entrance.figure-pattern-count
        entrance.legs-count-equation entrance.views-surface-area entrance.composite-squares-area
        entrance.range-count-multiples entrance.views-surface-area entrance.solve-linear-equation
        entrance.composite-squares-area entrance.number-triple-conditions entrance.fraction-of-whole-equation
        entrance.mean-total-parts entrance.views-surface-area entrance.fraction-of-remainder
        entrance.row-pattern-position entrance.wire-shapes-perimeter''',
    '2558': '''
        entrance.solve-linear-equation entrance.pouring-shares entrance.ratio-chain-parts
        entrance.row-pattern-position entrance.composite-squares-area entrance.shaded-area-circles
        entrance.flip-figures entrance.overlap-outline entrance.stacked-blocks-volume entrance.overlap-outline
        entrance.ratio-chain-parts entrance.scoring-equation entrance.gcd-spacing entrance.shaded-area-circles
        entrance.lcm-meeting-time entrance.figure-pattern-count entrance.fraction-of-whole-equation
        entrance.ratio-chain-parts entrance.overlap-outline entrance.inequality-bounds
        entrance.composite-squares-area entrance.small-integer-system entrance.composite-squares-area
        entrance.work-backwards-money entrance.figure-pattern-count entrance.range-count-multiples
        entrance.shaded-area-circles entrance.magic-square entrance.sign-grid-count entrance.shaded-area-circles''',
    '2559': '''
        entrance.shaded-area-circles entrance.rate-over-time entrance.legs-count-equation
        entrance.fraction-order-of-operations entrance.wire-shapes-perimeter entrance.fraction-of-whole-equation
        entrance.mean-total-parts entrance.composite-squares-area entrance.solid-lines-planes
        entrance.shaded-area-circles entrance.distinct-digit-numbers entrance.arithmetic-sum
        entrance.angle-sum-straight-line entrance.venn-region-counts entrance.grid-path-count
        entrance.solid-net-folding entrance.venn-region-counts entrance.best-buy-unit-price
        entrance.figure-pattern-count entrance.paper-folding entrance.gcd-spacing entrance.program-flow-steps
        entrance.range-count-multiples entrance.angle-sum-straight-line entrance.figure-pattern-count
        entrance.table-reading entrance.views-surface-area entrance.ceiling-division-units entrance.chart-two-series
        entrance.views-surface-area''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'TEDET คณิตศาสตร์ ป.6 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
