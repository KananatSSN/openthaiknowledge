"""Write ``sheet.json`` for the สมาคมคณิตศาสตร์ฯ ม.ปลาย sheets, Rathcenter edition (re-runnable).

Same method as ``sheet_digestion_wichasaman_sheets.py``, whose ``build`` it uses.

Usage: ``PYTHONPATH=. python docs/for_admin/sheet_digestion_samakhom_sheets.py``
"""
from sheet_digestion_wichasaman_sheets import build

PAPERS = {2554: 3780, 2555: 3783, 2556: 3781, 2557: 3782, 2558: 3791, 2559: 3788, 2560: 3787, 2561: 3790, 2562: 3789,
          2566: 3785, 2567: 3784, 2568: 3786}

if __name__ == '__main__':
    for year, number in PAPERS.items():
        build(f'{number}-{year}.pdf', f'samakhom_m6_{year}_math')
