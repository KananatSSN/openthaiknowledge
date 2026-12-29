"""Write ``sheet.json`` for the ASMOPSS ม.6 mathematics sheets (re-runnable).

Solvers: ``otk/sheets/asmopss<bank number>_math/qNN.py``. The rest of each record comes from the bank digest, the solver's
docstring (title) and the unit that claims the item's tag (topic). The printed keys were compared after solving.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_asmopss_m6_sheets.py``
"""
import importlib
import json

import sheet_digestion_wichasaman_sheets as base

FOLDER = 'mathematics/level/secondary-6'
# bank number -> (year, PDF page of the key)
PAPERS = {3545: ('พ.ศ. 2567', 9), 3548: ('พ.ศ. 2568', 9), 3568: ('พ.ศ. 2569', 12)}
# items where the printed key does not follow from the question
KEY_WRONG = {
    (3545, 3): 'เฉลยพิมพ์ 4 แต่ f(5) = 33 และ f(−1) = −1/2 ตามเงื่อนไขที่พิมพ์ จึงได้ 32.5',
    (3545, 6): 'เฉลยพิมพ์ 15 ซึ่งนับตัวคูณ 3 เพียงครั้งเดียว ผลคูณมีตัวคูณ 3 อยู่ 7770 ตัว',
    (3545, 8): 'เฉลยพิมพ์ 77 แต่พื้นที่คือครึ่งวงกลมรัศมี 2 เท่ากับ 44/7',
    (3545, 10): 'เฉลยพิมพ์ 173 ซึ่งเป็นความสูงเมื่อมุมเงยเป็น 30° และ 60°; มุมที่พิมพ์ให้ 136.8 เมตร',
    (3545, 20): 'เฉลยพิมพ์ 81 แต่ตารางให้เกรด 4 ตั้งแต่ 80 คะแนน',
    (3545, 21): 'เฉลยพิมพ์ 3 แต่ log₃ √3 = 0.5',
    (3548, 6): 'เฉลยพิมพ์ 0.75 ซึ่งเป็นค่าเมื่อเริ่มที่ n = 1; ผลบวกที่พิมพ์เริ่มที่ n = 0 ได้ 3',
    (3548, 9): 'เฉลยพิมพ์ 15 แต่ 195° เป็นคำตอบในช่วงด้วย ผลบวกจึงเป็น 210',
}
EXTRA = {
    (3545, 12): 'เฉลยให้เฉพาะสามหลักท้าย (730)',
    (3545, 25): 'เฉลยให้เฉพาะสามหลักท้าย (689)',
    (3548, 3): 'เงื่อนไขขัดแย้งกันเองเมื่อแทน y อื่น คำตอบมาจาก y = 1',
    (3568, 24): 'มีสองคำตอบ และเฉลยรับทั้งสองค่า',
}


def build(number):
    year, key_page = PAPERS[number]
    sheet_id = f'asmopss{number}_math'
    pdf, = (base.BANK / FOLDER).glob(f'{number}-*.pdf')
    rel = pdf.relative_to(base.BANK).as_posix()
    digest = json.loads((base.BANK / '_digest' / rel).with_suffix('.json').read_text())
    pkg = base.ROOT / 'otk' / 'sheets' / sheet_id
    topics, items = base.topics_by_tag(), []
    for it in digest['items']:
        n = it['number']
        choices = '  '.join(f'({k}) {v}' for k, v in it.get('choices', {}).items())
        extra = f'; {EXTRA[number, n]}' if (number, n) in EXTRA else ''
        source = KEY_WRONG.get((number, n)) or f'เฉลยท้ายเอกสาร (PDF หน้า {key_page}) ตรงกับตัวแก้'
        items.append({
            'number': n,
            'solver': f'q{n:02d}',
            'title': base.title_of(pkg / f'q{n:02d}.py', n),
            'source': it['stem'] + ('\n' + choices if choices else ''),
            'page': it['pages'][0] if it.get('pages') else 0,
            'figure': 'อ่านค่าจากรูปหรือตาราง; ดู docstring ของตัวแก้' if it.get('figure') else '',
            'figure_asset': '',
            'topic': topics[it['tag']],
            'answer': str(importlib.import_module(f'otk.sheets.{sheet_id}.q{n:02d}').ANSWER),
            'generator': '',
            'note': source + extra,
        })
    sheet = {
        'sheet_id': sheet_id,
        'title': f'ASMOPSS Thailand คณิตศาสตร์ ม.6 รอบความเป็นเลิศ ระดับประเทศ ({year})',
        'source_pdf': f'openthaiknowledge-bank/{rel}',
        'subject': 'คณิตศาสตร์',
        'level': 'ม.6',
        'note': base.NOTE_FILL_IN,
        'items': items,
    }
    (pkg / 'sheet.json').write_text(json.dumps(sheet, ensure_ascii=False, indent=2) + '\n')
    print(f'{sheet_id}: {len(items)} items')


if __name__ == '__main__':
    for number in PAPERS:
        build(number)
