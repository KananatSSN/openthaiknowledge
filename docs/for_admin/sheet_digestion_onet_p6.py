"""Knowledge claims for the O-NET mathematics papers of ป.6 (re-runnable, idempotent).

``mathematics/level/primary-6/*-O-NET-.6-*.pdf``, claimed by their exam tag ``O-NET คณิตศาสตร์ ป.6 (month year/n)``.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_onet_p6.py``
"""
from sheet_digestion_pat1_wave1 import apply

NEW = {
    'entrance-primary-shapes': [
        {
            'id': 'math.entrance.mirror-completed-figure',
            'kind': 'procedure',
            'title': 'ต่อรูปให้สมมาตรรอบแกน แล้วหาความยาวรอบรูปหรือพื้นที่',
            'statement': 'ส่วนที่สะท้อนเท่ากันทุกประการกับรูปเดิม พื้นที่จึงเป็นสองเท่า แต่ความยาวรอบรูปต้องตัดส่วนที่อยู่บนแกนสมมาตรออกก่อนคูณสอง',
            'steps': [
                'หาแกนสมมาตรและสะท้อนทุกจุดไปยังอีกข้างในระยะที่เท่ากัน',
                'นับความยาวรอบรูปของครึ่งรูปโดยไม่นับส่วนที่อยู่บนแกน แล้วคูณสอง',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-ratio': [
        {
            'id': 'math.entrance.shortest-route-network',
            'kind': 'procedure',
            'title': 'เส้นทางสั้นที่สุดในแผนผัง',
            'statement': 'ระยะทางของเส้นทางคือผลบวกของระยะทางแต่ละช่วง เส้นทางที่มีจำนวนช่วงมากกว่าอาจสั้นกว่าได้',
            'steps': [
                'แจกแจงเส้นทางที่เป็นไปได้ผ่านจุดที่กำหนด',
                'รวมระยะทางทุกช่วงของแต่ละเส้นทางแล้วเปรียบเทียบ',
                'ใช้มาตราส่วนเปลี่ยนเป็นระยะทางจริงในขั้นสุดท้าย',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
    'entrance-primary-whole-numbers': [
        {
            'id': 'math.entrance.primes-in-range',
            'kind': 'procedure',
            'title': 'หาจำนวนเฉพาะในช่วงที่กำหนด',
            'statement': 'จำนวนเฉพาะคือจำนวนนับที่มากกว่า 1 และมีตัวหารเพียง 1 กับตัวมันเอง คำว่า ระหว่าง ไม่รวมจำนวนที่เป็นปลายช่วง',
            'steps': [
                'เขียนจำนวนในช่วงโดยไม่รวมปลายช่วง',
                'ตัดจำนวนที่หารด้วย 2, 3, 5, … ลงตัว โดยลองตัวหารเฉพาะที่กำลังสองไม่เกินจำนวนนั้น',
            ],
            'sources': [],
            'covered_by': [],
        },
    ],
}

# month and year of the exam -> unit(s) of the items in order, without ``math.``
OWN = {
    'ก.พ. 2559': '''
        entrance.shaded-percent-grid primary4.rounding-statement entrance.compare-decimal-times entrance.gcd-spacing
        entrance.decimal-money-word entrance.multi-step-money entrance.square-sector-shaded
        entrance.mirror-completed-figure primary5.fraction-decimal-to-percent entrance.solid-net-folding
        entrance.quadrilateral-properties entrance.decimal-money-word primary6.sector-amount
        entrance.event-certainty entrance.shortest-route-network entrance.linear-distribution-equation
        entrance.figure-pattern-count entrance.lcm-meeting-time primary6.discounted-price primary5.box-volume''',
    'ก.พ. 2560': '''
        entrance.decimal-place-value entrance.map-directions entrance.parallel-angle-chase
        entrance.tank-volume-fraction entrance.solve-linear-equation primary6.rectangle-minus-triangle
        primary6.circumference-distance entrance.event-certainty primary6.area-from-base-height
        entrance.compare-discounts entrance.table-reading entrance.primes-in-range
        primary5.decimal-round-final-expression entrance.table-reading primary4.decimal-order entrance.prism-net
        primary5.percent-of-amount entrance.figure-pattern-count entrance.gcd-spacing
        entrance.ceiling-division-units''',
    'ก.พ. 2561': '''
        entrance.fraction-order-of-operations primary4.compare-order-fractions entrance.fraction-decimal-conversion
        primary4.rounding-statement primary3.denomination-total entrance.gcd-lcm-statements primary5.letter-cycle
        entrance.weight-relations entrance.parallel-angle-chase entrance.triangle-angle-sum
        primary6.right-triangle-area entrance.arc-perimeter entrance.prism-net entrance.chart-two-series
        entrance.event-certainty entrance.whole-from-percent entrance.rate-over-time
        entrance.fraction-order-of-operations primary5.repeated-box-volume primary6.sector-amount''',
    'ก.พ. 2562': '''
        entrance.fraction-decimal-conversion entrance.fraction-order-of-operations entrance.gcd-lcm-statements
        primary4.rounding-statement primary6.discounted-price primary6.decimal-bag-count
        entrance.shortest-route-network primary5.box-volume entrance.clock-elapsed-time
        entrance.wire-shapes-perimeter entrance.prism-net entrance.quadrilateral-properties
        entrance.parallel-angle-chase entrance.arithmetic-pattern-term entrance.event-certainty
        primary5.line-graph-read entrance.solve-linear-equation entrance.multi-step-money
        primary5.missing-box-dimension entrance.chart-two-series''',
    'ก.พ. 2563': '''
        entrance.compare-decimal-times primary4.rounding-statement entrance.fraction-order-of-operations
        entrance.gcd-lcm-statements primary5.profit-loss-price entrance.compare-fraction-expressions
        entrance.clock-elapsed-time entrance.ceiling-division-units entrance.map-scale-ratio entrance.arc-perimeter
        entrance.quadrilateral-properties entrance.solid-net-folding entrance.quadrilateral-properties
        entrance.arithmetic-pattern-term entrance.event-certainty entrance.chart-two-series
        entrance.solve-linear-equation primary6.right-triangle-area entrance.tank-volume-fraction
        primary6.sector-amount''',
}

if __name__ == '__main__':
    apply([('math.' + uid, f'O-NET คณิตศาสตร์ ป.6 ({sat}/{n})') for sat, text in OWN.items()
           for n, joined in enumerate(text.split(), 1) for uid in joined.split('+')], {}, NEW, {})
