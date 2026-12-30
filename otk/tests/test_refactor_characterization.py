"""Frozen contracts for the retained domain layer.

What survives here is what the refactor promised not to change: a seeded
question's exact output, the PDF renderer's output shape, and the size and
filing of the published set registry. The rest of this module used to freeze
the pre-refactor FastAPI app — its route surface, its session signing, its coin
ledger and its role gates — and went with that app when the SvelteKit stack
replaced it. The EXP and mastery curves it also pinned now live with TutorRank,
in its ``services/generator/tests/legacy_reference.py``.
"""

from __future__ import annotations

import io
from random import Random

from otk.core import REGISTRY, generate
from otk.core.render import render_pdf
from otk.core.worksheet import Worksheet, build_worksheet
from otk.tools.sheetpipe import load_sheet, solver_modules
from otk.tools.sheetpipe.spec import sheet_ids


def test_seeded_question_has_golden_semantics():
    question = generate("math.one_digit_plus_with_carry", Random(20260824))
    assert question.model_dump() == {
        "type": "math.one_digit_plus_with_carry",
        "topic": "การบวก",
        "level": "ป.1",
        "stem": [{"kind": "math", "tex": "8 + 7"}],
        # Re-pinned when rank balancing landed (MCQ_GUESSABILITY.md): the old
        # draw offered 13, 10, 11 beside 15, so the answer was always the largest.
        "choices": [
            {"content": [{"kind": "math", "tex": "15"}]},
            {"content": [{"kind": "math", "tex": "17"}]},
            {"content": [{"kind": "math", "tex": "11"}]},
            {"content": [{"kind": "math", "tex": "10"}]},
        ],
        "answer": 0,
        # The set-level strategy hint (types/math_hints.py), shown after answering.
        "hint": [
            {'kind': 'text', 'text': 'เติมให้ครบ 10 ก่อน เช่น '},
            {'kind': 'math', 'tex': '9 + 3'},
            {'kind': 'text', 'text': ' คิดเป็น '},
            {'kind': 'math', 'tex': '9 + 1 = 10'},
            {'kind': 'text', 'text': ' แล้วบวกที่เหลืออีก 2 ได้ 12'},
        ],
    }


def test_pdf_output_contract_is_frozen():
    config = Worksheet(
        title="Phase 0",
        generators={"math.one_digit_plus_with_carry": 1},
        num_problems=6,
        problems_per_page=6,
        answer_key=True,
        seed=20260824,
    )
    questions = build_worksheet(config, Random(config.seed))
    output = io.BytesIO()
    render_pdf(config, questions, output)

    assert len(questions) == 6
    assert output.getvalue().startswith(b"%PDF-")
    assert len(output.getvalue()) > 1_000


def test_sheet_publication_manifest_is_frozen():
    expected = {
        "alevel19982_math": (30, 30, 0, 0),
        "alevel19983_math": (30, 30, 0, 0),
        "alevel19984_math": (30, 30, 0, 0),
        "alevel19985_math": (30, 30, 0, 0),
        "alevel19992_math": (30, 30, 0, 0),
        "alevel19993_math": (30, 30, 0, 0),
        "alevel19994_math": (30, 30, 0, 0),
        "alevel23413_math": (30, 30, 0, 0),
        "onet103114_math": (40, 40, 0, 0),
        "onet103096_math": (40, 40, 0, 0),
        "onet20012_math": (32, 32, 0, 0),
        "onet103073_math": (40, 40, 0, 0),
        "onet27103_math": (25, 25, 0, 0),
        "onet7783_math": (25, 25, 0, 0),
        "onet103154_math": (40, 40, 0, 0),
        "onet103143_math": (40, 40, 0, 0),
        "onet103128_math": (40, 40, 0, 0),
        "onet939934_math": (40, 40, 0, 0),
        "onet2944650_math": (40, 40, 0, 0),
        "entrance15359_math": (35, 35, 0, 0),
        "entrance15360_math": (35, 35, 0, 0),
        "entrance15374_math": (35, 35, 0, 0),
        "entrance15375_math": (35, 35, 0, 0),
        "entrance15361_math": (36, 36, 0, 0),
        "entrance15362_math": (36, 36, 0, 0),
        "entrance15376_math": (36, 36, 0, 0),
        "entrance15377_math": (36, 36, 0, 0),
        "entrance15363_math": (36, 36, 0, 0),
        "entrance15364_math": (36, 36, 0, 0),
        "entrance15378_math": (36, 36, 0, 0),
        "entrance15379_math": (36, 36, 0, 0),
        "entrance15365_math": (36, 36, 0, 0),
        "entrance15366_math": (36, 36, 0, 0),
        "entrance15380_math": (36, 36, 0, 0),
        "entrance15381_math": (36, 36, 0, 0),
        "entrance15367_math": (36, 36, 0, 0),
        "entrance15368_math": (36, 36, 0, 0),
        "entrance15382_math": (36, 36, 0, 0),
        "entrance15383_math": (36, 36, 0, 0),
    "entrance15369_math": (34, 34, 0, 0),
    "entrance15384_math": (35, 35, 0, 0),
    "entrance15370_math": (34, 34, 0, 0),
    "entrance15371_math": (34, 34, 0, 0),
    "entrance15372_math": (34, 34, 0, 0),
    "entrance15385_math": (50, 50, 0, 0),
    "entrance15386_math": (62, 62, 0, 0),
    "entrance15387_math": (62, 62, 0, 0),
    "entrance15388_math": (62, 62, 0, 0),
    "entrance15389_math": (47, 47, 0, 0),
    "entrance15390_math": (47, 47, 0, 0),
    "entrance15391_math": (47, 47, 0, 0),
    "entrance15392_math": (47, 47, 0, 0),
    "entrance15393_math": (47, 47, 0, 0),
    "entrance15394_math": (47, 47, 0, 0),
    "entrance15395_math": (47, 47, 0, 0),
    "entrance15396_math": (47, 47, 0, 0),
    "entrance15397_math": (50, 50, 0, 0),
    "entrance15398_math": (50, 50, 0, 0),
    "entrance15399_math": (50, 50, 0, 0),
    "entrance15400_math": (50, 50, 0, 0),
    "entrance15401_math": (48, 48, 0, 0),
    "entrance15402_math": (50, 50, 0, 0),
    "entrance15403_math": (50, 50, 0, 0),
    "entrance15404_math": (48, 48, 0, 0),
    "entrance15405_math": (50, 50, 0, 0),
    "entrance15406_math": (49, 49, 0, 0),
    "asmopss3545_math": (25, 25, 0, 0),
    "asmopss3548_math": (25, 25, 0, 0),
    "asmopss3568_math": (25, 25, 0, 0),
    "phetyod9960_math": (60, 60, 0, 0),
    "phetyod9592_math": (40, 40, 0, 0),
    "phetyod10175_math": (60, 60, 0, 0),
    "phetyod10180_math": (70, 70, 0, 0),
    "scholar30662_math": (15, 15, 0, 0),
    "scholar29093_math": (15, 15, 0, 0),
    "alevel23548_math": (30, 30, 0, 0),
    "samakhom10089_math": (166, 166, 0, 0),
    "samakhom9475_math": (129, 129, 0, 0),
    "pat1_23528_math": (8, 8, 0, 0),
    "pat1_23529_math": (4, 4, 0, 0),
    "tmc8058_math": (30, 30, 0, 0),
    "tmc8042_math": (30, 30, 0, 0),
    "tmc8050_math": (30, 30, 0, 0),
    "tmc7982_math": (30, 30, 0, 0),
    "tmc8002_math": (30, 30, 0, 0),
    "tmc7992_math": (30, 30, 0, 0),
    "tmc8012_math": (30, 30, 0, 0),
    "tmc8032_math": (30, 30, 0, 0),
    "tmc8057_math": (30, 30, 0, 0),
    "tmc8041_math": (30, 30, 0, 0),
    "tmc8049_math": (30, 30, 0, 0),
    "tmc7981_math": (30, 30, 0, 0),
    "tmc8001_math": (30, 30, 0, 0),
    "tmc7991_math": (30, 30, 0, 0),
    "tmc8011_math": (30, 30, 0, 0),
    "tmc8031_math": (30, 30, 0, 0),
    "tmc8056_math": (30, 30, 0, 0),
    "tmc8040_math": (30, 30, 0, 0),
    "tmc8048_math": (30, 30, 0, 0),
    "tmc7980_math": (30, 30, 0, 0),
    "tmc8000_math": (30, 30, 0, 0),
    "tmc7990_math": (30, 30, 0, 0),
    "tmc8010_math": (30, 30, 0, 0),
    "tmc8030_math": (30, 30, 0, 0),
    "tmc8055_math": (30, 30, 0, 0),
    "tmc8039_math": (30, 30, 0, 0),
    "tmc8047_math": (30, 30, 0, 0),
    "tmc7979_math": (30, 30, 0, 0),
    "tmc7999_math": (30, 30, 0, 0),
    "tmc7989_math": (30, 30, 0, 0),
    "tmc8009_math": (30, 30, 0, 0),
    "tmc8029_math": (30, 30, 0, 0),
    "tmc8054_math": (30, 30, 0, 0),
    "tmc8038_math": (30, 30, 0, 0),
    "tmc8046_math": (30, 30, 0, 0),
    "tmc7978_math": (30, 30, 0, 0),
    "tmc7998_math": (30, 30, 0, 0),
    "tmc7988_math": (30, 30, 0, 0),
    "tmc8008_math": (30, 30, 0, 0),
    "tmc8028_math": (30, 30, 0, 0),
    "onet928428_math": (30, 30, 0, 0),
    "onet103109_math": (30, 30, 0, 0),
    "onet103091_math": (25, 25, 0, 0),
    "onet27072_math": (25, 25, 0, 0),
    "onet2944899_math": (25, 25, 0, 0),
    "onet27076_math": (25, 25, 0, 0),
    "onet2944950_math": (20, 20, 0, 0),
    "onet27082_math": (20, 20, 0, 0),
    "onet13143_math": (20, 20, 0, 0),
    "onet7726_math": (20, 20, 0, 0),
    "onet7730_math": (20, 20, 0, 0),
    "onet26752_math": (30, 30, 0, 0),
    "onet928372_math": (20, 20, 0, 0),
    "onet103102_math": (20, 20, 0, 0),
    "onet103087_math": (20, 20, 0, 0),
    "onet103077_math": (20, 20, 0, 0),
    "onet103064_math": (20, 20, 0, 0),
    "onet3910_math": (20, 20, 0, 0),
    "onet3906_math": (15, 15, 0, 0),
    "onet13103_math": (15, 15, 0, 0),
    "onet3902_math": (15, 15, 0, 0),
    "onet3898_math": (15, 15, 0, 0),
    "onet3895_math": (15, 15, 0, 0),
    "tedet2607_math": (30, 30, 0, 0),
    "tedet2605_math": (30, 30, 0, 0),
    "tedet2603_math": (30, 30, 0, 0),
    "tedet9889_math": (30, 30, 0, 0),
    "tedet9914_math": (30, 30, 0, 0),
    "tedet2597_math": (30, 30, 0, 0),
    "tedet10823_math": (30, 30, 0, 0),
    "tedet9716_math": (30, 30, 0, 0),
    "tedet10723_math": (30, 30, 0, 0),
    "tedet10088_math": (30, 30, 0, 0),
    "tedet9515_math": (30, 30, 0, 0),
    "tedet10571_math": (30, 30, 0, 0),
    "tedet2583_math": (30, 30, 0, 0),
    "tedet2581_math": (30, 30, 0, 0),
    "tedet2579_math": (30, 30, 0, 0),
    "tedet2577_math": (30, 30, 0, 0),
    "tedet2575_math": (30, 30, 0, 0),
    "tedet11009_math": (30, 30, 0, 0),
    "tedet9445_math": (30, 30, 0, 0),
    "tedet2571_math": (30, 30, 0, 0),
    "tedet10824_math": (30, 30, 0, 0),
    "tedet11098_math": (30, 30, 0, 0),
    "tedet10639_math": (30, 30, 0, 0),
    "tedet9948_math": (30, 30, 0, 0),
    "tedet10385_math": (30, 30, 0, 0),
    "tedet9756_math": (30, 30, 0, 0),
    "tedet2557_math": (30, 30, 0, 0),
    "tedet2555_math": (30, 30, 0, 0),
    "tedet2553_math": (30, 30, 0, 0),
    "tedet2551_math": (30, 30, 0, 0),
    "tedet2549_math": (30, 30, 0, 0),
    "tedet11230_math": (30, 30, 0, 0),
    "tedet10778_math": (30, 30, 0, 0),
    "tedet2543_math": (30, 30, 0, 0),
    "tedet11325_math": (30, 30, 0, 0),
    "tedet10692_math": (30, 30, 0, 0),
    "tedet10827_math": (30, 30, 0, 0),
    "tedet9804_math": (30, 30, 0, 0),
    "tedet10699_math": (30, 30, 0, 0),
    "tedet11364_math": (30, 30, 0, 0),
    "tedet2529_math": (30, 30, 0, 0),
    "tedet2527_math": (30, 30, 0, 0),
    "tedet2636_math": (30, 30, 0, 0),
    "tedet2634_math": (30, 30, 0, 0),
    "tedet2632_math": (30, 30, 0, 0),
    "tedet2630_math": (30, 30, 0, 0),
    "tedet2628_math": (30, 30, 0, 0),
    "tedet2626_math": (30, 30, 0, 0),
    "tedet2623_math": (30, 30, 0, 0),
    "tedet2621_math": (30, 30, 0, 0),
    "tedet2619_math": (30, 30, 0, 0),
    "tedet2617_math": (30, 30, 0, 0),
    "tedet2615_math": (30, 30, 0, 0),
    "tedet2613_math": (30, 30, 0, 0),
    "tedet2611_math": (30, 30, 0, 0),
    "tedet2609_math": (30, 30, 0, 0),
    "tedet2664_math": (30, 30, 0, 0),
    "tedet2662_math": (30, 30, 0, 0),
    "tedet2660_math": (30, 30, 0, 0),
    "tedet2654_math": (30, 30, 0, 0),
    "tedet2640_math": (30, 30, 0, 0),
    "tedet2638_math": (30, 30, 0, 0),
    "tedet10629_math": (30, 30, 0, 0),
    "tedet11368_math": (30, 30, 0, 0),
    "tedet10801_math": (30, 30, 0, 0),
    "tedet10954_math": (30, 30, 0, 0),
    "tedet10129_math": (30, 30, 0, 0),
    "tedet11119_math": (30, 30, 0, 0),
    "tedet2691_math": (30, 30, 0, 0),
    "tedet2689_math": (30, 30, 0, 0),
    "tedet2687_math": (30, 30, 0, 0),
    "tedet2681_math": (30, 30, 0, 0),
    "tedet2668_math": (30, 30, 0, 0),
    "tedet2666_math": (30, 30, 0, 0),
    "tedet10422_math": (30, 30, 0, 0),
    "tedet10254_math": (30, 30, 0, 0),
    "tedet9510_math": (30, 30, 0, 0),
    "tedet9951_math": (30, 30, 0, 0),
    "tedet10397_math": (30, 30, 0, 0),
    "tedet10652_math": (30, 30, 0, 0),
    "tedet10253_math": (30, 30, 0, 0),
    "tedet11021_math": (30, 30, 0, 0),
    "tedet2719_math": (30, 30, 0, 0),
    "tedet2717_math": (30, 30, 0, 0),
    "tedet2715_math": (30, 30, 0, 0),
    "tedet2709_math": (30, 30, 0, 0),
    "tedet2695_math": (30, 30, 0, 0),
    "tedet2693_math": (30, 30, 0, 0),
    "tedet9609_math": (30, 30, 0, 0),
    "tedet11105_math": (30, 30, 0, 0),
    "tedet11091_math": (30, 30, 0, 0),
    "tedet10983_math": (30, 30, 0, 0),
    "tedet11166_math": (30, 30, 0, 0),
    "tedet9976_math": (30, 30, 0, 0),
    "tedet10770_math": (30, 30, 0, 0),
    "tedet9494_math": (30, 30, 0, 0),
    "tedet22087_math": (29, 29, 0, 0),
    "tedet22088_math": (30, 30, 0, 0),
    "tedet22089_math": (30, 30, 0, 0),
    "tedet2737_math": (30, 30, 0, 0),
    "tedet22098_math": (30, 30, 0, 0),
    "tedet2721_math": (30, 30, 0, 0),
    "tedet10545_math": (30, 30, 0, 0),
    "tedet9875_math": (30, 30, 0, 0),
    "tedet9548_math": (30, 30, 0, 0),
    "tedet9868_math": (30, 30, 0, 0),
    "tedet9404_math": (30, 30, 0, 0),
    "tedet10039_math": (30, 30, 0, 0),
    "tedet9738_math": (30, 30, 0, 0),
    "tedet11202_math": (30, 30, 0, 0),
        "posn2560_biology": (130, 130, 130, 0),
        "anet_2549_math": (35, 35, 0, 0),
        "anet_2550_math": (35, 35, 0, 0),
        "anet_2551_math": (35, 35, 0, 0),
        "anet_2552_math": (35, 35, 0, 0),
        "preolympiad30886_math": (100, 100, 0, 0),
        "preolympiad30890_math": (80, 80, 0, 0),
        "preolympiad30891_math": (80, 80, 0, 0),
        "preolympiad30894_math": (80, 80, 0, 0),
        "samakhom_m6_2554_math": (35, 35, 0, 0),
        "samakhom_m6_2555_math": (35, 35, 0, 0),
        "samakhom_m6_2556_math": (35, 35, 0, 0),
        "samakhom_m6_2557_math": (35, 35, 0, 0),
        "samakhom_m6_2558_math": (35, 35, 0, 0),
        "samakhom_m6_2559_math": (35, 35, 0, 0),
        "samakhom_m6_2560_math": (35, 35, 0, 0),
        "samakhom_m6_2561_math": (35, 35, 0, 0),
        "samakhom_m6_2562_math": (25, 25, 0, 0),
        "samakhom_m6_2566_math": (25, 25, 0, 0),
        "samakhom_m6_2567_math": (25, 25, 0, 0),
        "samakhom_m6_2568_math": (26, 26, 0, 0),
        "pat1_2552_jul_math": (50, 50, 0, 0),
        "pat1_2552_mar_math": (50, 50, 0, 0),
        "pat1_2552_oct_math": (50, 50, 0, 0),
        "pat1_2553_mar_math": (50, 50, 0, 0),
        "pat1_2553_jul_math": (50, 50, 0, 0),
        "pat1_2553_oct_math": (50, 50, 0, 0),
        "pat1_2554_mar_math": (50, 50, 0, 0),
        "pat1_2554_dec_math": (50, 50, 0, 0),
        "pat1_2555_mar_math": (50, 50, 0, 0),
        "pat1_2555_oct_math": (50, 50, 0, 0),
        "pat1_2556_mar_math": (50, 50, 0, 0),
        "pat1_2557_mar_math": (45, 45, 0, 0),
        "pat1_2557_apr_math": (45, 45, 0, 0),
        "pat1_2557_nov_math": (45, 45, 0, 0),
        "pat1_2558_mar_math": (45, 45, 0, 0),
        "pat1_2558_oct_math": (45, 45, 0, 0),
        "pat1_2559_mar_math": (45, 45, 0, 0),
        "pat1_2559_oct_math": (45, 45, 0, 0),
        "pat1_2560_math": (45, 45, 0, 0),
        "pat1_2561_math": (45, 45, 0, 0),
        "pat1_2562_math": (45, 45, 0, 0),
        "pat1_2563_math": (45, 45, 0, 0),
        "posn2560_chemistry": (70, 70, 70, 0),
        "posn2561_chemistry": (75, 75, 75, 0),
        "posn2562_chemistry": (75, 75, 75, 0),
        "tpho2565_physics": (22, 22, 22, 0),
        "tpho2566_physics": (48, 48, 48, 0),
        "tpho2567_physics": (44, 44, 44, 0),
        "tpho2569_physics": (37, 37, 37, 0),
        "tpho2564_physics": (29, 29, 29, 0),
        "tpho2563_physics": (20, 20, 20, 0),
        "tpho2562_physics": (24, 24, 24, 0),
        "tpho2561_physics": (22, 22, 22, 0),
        "tpho2560_physics": (20, 20, 20, 0),
        "tpho2559_physics": (23, 23, 23, 0),
        "tpho2558_physics": (17, 17, 17, 0),
        "tpho2557_physics": (17, 17, 17, 0),
        "tpho2556_physics": (21, 21, 21, 0),
        "tpho2555_physics": (18, 18, 18, 0),
        "tpho2554_physics": (20, 20, 20, 0),
        "tpho2553_physics": (14, 14, 14, 0),
        "tpho2552_physics": (16, 16, 16, 0),
        "tpho2551_physics": (15, 15, 15, 0),
        "tpho2550_physics": (16, 16, 16, 0),
        "tpho2549_physics": (14, 14, 14, 0),
        "tpho2548_physics": (19, 19, 19, 0),
        "tpho2547_physics": (15, 15, 15, 0),
        "tpho2546_physics": (21, 21, 21, 0),
        "tpho2545_physics": (17, 17, 17, 0),
        "posn2569_physics": (30, 30, 30, 0),
        "posn2568_physics": (25, 25, 25, 0),
        "posn2567_physics": (16, 16, 16, 0),
        "posn2566_physics": (28, 28, 28, 0),
        "posn2565_physics": (30, 30, 30, 0),
        "posn2564_physics": (30, 30, 30, 0),
        "posn2562_physics": (26, 26, 26, 0),
        "posn2561_physics": (30, 30, 30, 0),
        "posn2560_physics": (30, 30, 30, 0),
        "posn2561_math": (30, 30, 30, 6),
        "posn2562_math": (30, 30, 30, 2),
        "posn2564_math": (30, 30, 30, 5),
        "posn2565_math": (30, 30, 30, 2),
        "posn2566_math": (30, 30, 30, 4),
        "posn2567_math": (30, 30, 30, 7),
        "posn2568_math": (30, 30, 30, 9),
        "posnnat2547_math": (27, 27, 27, 0),
        "posnnat2548_math": (27, 27, 27, 0),
        "posnnat2549_math": (24, 24, 24, 0),
        "posnnat2550_math": (24, 24, 24, 0),
        "posnnat2551_math": (16, 16, 16, 0),
        "posnnat2552_math": (16, 16, 16, 0),
        "posnnat2553_math": (16, 16, 16, 0),
        "posnnat2554_math": (12, 12, 12, 0),
        "posnnat2555_math": (12, 12, 12, 0),
        "posnnat2556_math": (12, 12, 12, 0),
        "posnnat2557_math": (8, 8, 8, 0),
        "posnnat2562_math": (10, 10, 10, 0),
        "posnnat2563_math": (10, 10, 10, 0),
        "posnnat2564_math": (10, 10, 10, 0),
        "posnnat2565_math": (10, 10, 10, 0),
        "posnnat2566_math": (10, 10, 10, 0),
        "posnnat2567_math": (10, 10, 10, 0),
        "buu73214_math": (19, 19, 0, 0),
        "buu73223_math": (18, 18, 0, 0),
        "buu73220_math": (21, 21, 0, 0),
        "buu73246_math": (18, 18, 0, 0),
        "buu73248_math": (16, 16, 0, 0),
        "buu73249_math": (11, 11, 0, 0),
        "buu73250_math": (17, 17, 0, 0),
        "buu73254_math": (17, 17, 0, 0),
        "buu73255_math": (16, 16, 0, 0),
        "buu73251_math": (17, 17, 0, 0),
        "buu73252_math": (20, 20, 0, 0),
        "buu73253_math": (17, 17, 0, 0),
        "buu73217_math": (23, 23, 0, 0),
        "buu73221_math": (23, 23, 0, 0),
        "buu73218_math": (22, 22, 0, 0),
        "buu73219_math": (27, 27, 0, 0),
        "buu73210_math": (28, 28, 0, 0),
        "buu73212_math": (27, 27, 0, 0),
        "buu73213_math": (31, 31, 0, 0),
        "buu73216_math": (28, 28, 0, 0),
        "buu73224_math": (24, 24, 0, 0),
        "buu73225_math": (28, 28, 0, 0),
        "buu73227_math": (29, 29, 0, 0),
        "buu73229_math": (23, 23, 0, 0),
        "buu73230_math": (24, 24, 0, 0),
        "buu73231_math": (22, 22, 0, 0),
        "buu73232_math": (22, 22, 0, 0),
        "buu73233_math": (22, 22, 0, 0),
        "buu73234_math": (20, 20, 0, 0),
        "buu73237_math": (24, 24, 0, 0),
        "buu73238_math": (22, 22, 0, 0),
        "buu73239_math": (37, 37, 0, 0),
        "buu73240_math": (22, 22, 0, 0),
        "buu73242_math": (21, 21, 0, 0),
        "buu73243_math": (23, 23, 0, 0),
        "buu73245_math": (26, 26, 0, 0),
        "buu73295_math": (28, 28, 0, 0),
        "ssru72718_math": (26, 26, 0, 0),
        "ssru72719_math": (25, 25, 0, 0),
        "ssru72730_math": (26, 26, 0, 0),
        "ssru72732_math": (25, 25, 0, 0),
        "ssru72745_math": (28, 28, 0, 0),
        "ssru72746_math": (26, 26, 0, 0),
        "ssru72747_math": (26, 26, 0, 0),
        "ssru72748_math": (28, 28, 0, 0),
        "ssru72749_math": (32, 32, 0, 0),
        "ssru72750_math": (26, 26, 0, 0),
        "ssru72751_math": (24, 24, 0, 0),
        "ssru72752_math": (17, 17, 0, 0),
        "ssru72753_math": (28, 28, 0, 0),
        "ssru72755_math": (25, 25, 0, 0),
        "ssru72761_math": (10, 10, 0, 0),
        "ssru72762_math": (12, 12, 0, 0),
        "ssru72764_math": (10, 10, 0, 0),
        "ssru72765_math": (12, 12, 0, 0),
        "ssru72766_math": (11, 11, 0, 0),
        "ssru72767_math": (13, 13, 0, 0),
        "ssru72768_math": (10, 10, 0, 0),
        "ssru72769_math": (13, 13, 0, 0),
        "ssru72770_math": (11, 11, 0, 0),
        "ssru72771_math": (10, 10, 0, 0),
        "ssru72772_math": (12, 12, 0, 0),
        "ssru72773_math": (12, 12, 0, 0),
        "kvis10035_math": (9, 9, 0, 0),
        "kvis8515_math": (16, 16, 0, 0),
        "kvis9694_math": (16, 16, 0, 0),
        "mwit3891_math": (3, 3, 0, 0),
        "mwit11349_math": (14, 14, 0, 0),
        "mwit8519_math": (13, 13, 0, 0),
        "mwit8352_math": (29, 29, 0, 0),
        "mwit8353_math": (24, 24, 0, 0),
        "mwit8354_math": (19, 19, 0, 0),
        "mwit8355_math": (26, 26, 0, 0),
        "mwit10507_math": (29, 29, 0, 0),
        "mwit10523_math": (20, 20, 0, 0),
        "mwit10526_math": (14, 14, 0, 0),
        "nud29931_math": (28, 28, 0, 0),
        "posnbkk4318480_math": (30, 30, 0, 0),
        "roiet30904_math": (37, 37, 0, 0),
        "kku23631_math": (34, 34, 0, 0),
        "kku30346_math": (40, 40, 0, 0),
        "kku30593_math": (31, 31, 0, 0),
        "kku46_math": (31, 31, 0, 0),
        "kku52_math": (29, 29, 0, 0),
        "kku74498_math": (29, 29, 0, 0),
        "psu29943_math": (40, 40, 0, 0),
        "psu7869_math": (40, 40, 0, 0),
        "psu7870_math": (40, 40, 0, 0),
        "psu7871_math": (40, 40, 0, 0),
        "psu7872_math": (39, 39, 0, 0),
        "psu7873_math": (40, 40, 0, 0),
        "psu7874_math": (38, 38, 0, 0),
        "pcshs13039_math": (25, 25, 0, 0),
        "pcshs29920_math": (23, 23, 0, 0),
        "pcshs30660_math": (24, 24, 0, 0),
        "pcshs3220_math": (26, 26, 0, 0),
        "pcshs3225_math": (26, 26, 0, 0),
        "pcshs8441_math": (25, 25, 0, 0),
        "samsen31123_math": (33, 33, 0, 0),
        "samsen31202_math": (34, 34, 0, 0),
        "samsen31203_math": (34, 34, 0, 0),
        "samsen3228_math": (18, 18, 0, 0),
        "satri22818_math": (20, 20, 0, 0),
        "satri23486_math": (22, 22, 0, 0),
        "satri23488_math": (19, 19, 0, 0),
        "satri23490_math": (24, 24, 0, 0),
        "satri3822_math": (28, 28, 0, 0),
        "satri3823_math": (19, 19, 0, 0),
        "swu23472_math": (20, 20, 0, 0),
        "swu8367_math": (19, 19, 0, 0),
        "swu8455_math": (25, 25, 0, 0),
        "swu9861_math": (13, 13, 0, 0),
        "ssk29646_math": (44, 44, 0, 0),
        "ssk29647_math": (41, 41, 0, 0),
        "ssk29648_math": (41, 41, 0, 0),
        "ssk29649_math": (41, 41, 0, 0),
        "ssk29650_math": (45, 45, 0, 0),
        "suan23482_math": (24, 24, 0, 0),
        "suan23484_math": (18, 18, 0, 0),
        "suan31124_math": (19, 19, 0, 0),
        "suan31126_math": (28, 28, 0, 0),
        "suan3205_math": (23, 23, 0, 0),
        "suan3208_math": (29, 29, 0, 0),
        "suan3226_math": (28, 28, 0, 0),
        "suan3826_math": (23, 23, 0, 0),
        "tu3848_math": (29, 29, 0, 0),
        "tu8548_math": (36, 36, 0, 0),
        "tu8550_math": (41, 41, 0, 0),
        "tu3843_math": (31, 31, 0, 0),
        "buu73228_math": (25, 25, 0, 0),
        "buu73294_math": (23, 23, 0, 0),
        "kvis12354_math": (2, 2, 0, 0),
        "posnbkk11318_math": (28, 28, 0, 0),
        "posnbkk23522_math": (27, 27, 0, 0),
        "posnbkk23530_math": (30, 30, 0, 0),
        "posnbkk23532_math": (28, 28, 0, 0),
        "yaso29580_math": (36, 36, 0, 0),
        "posn2569_math": (29, 29, 0, 0),
        "m3_5196_math": (37, 37, 0, 0),
        "m3_5198_math": (34, 34, 0, 0),
        "m3_5202_math": (35, 35, 0, 0),
        "p6_4867_math": (21, 21, 0, 0),
        "p6_4868_math": (15, 15, 0, 0),
        "p6_4870_math": (19, 19, 0, 0),
        "p6_4871_math": (13, 13, 0, 0),
        "p6_4898_math": (15, 15, 0, 0),
        "p6_4901_math": (10, 10, 0, 0),
        "p6_4904_math": (19, 19, 0, 0),
        "p6_4907_math": (12, 12, 0, 0),
        "p5_4685_math": (22, 22, 0, 0),
        "p5_4686_math": (20, 20, 0, 0),
        "p5_4688_math": (20, 20, 0, 0),
        "p5_4697_math": (22, 22, 0, 0),
        "p5_4703_math": (22, 22, 0, 0),
        "p5_4706_math": (20, 20, 0, 0),
        "p5_4709_math": (22, 22, 0, 0),
        "p5_4712_math": (20, 20, 0, 0),
        "p5_4715_math": (22, 22, 0, 0),
        "p5_4718_math": (20, 20, 0, 0),
        "p5_4721_math": (22, 22, 0, 0),
        "p5_4722_math": (20, 20, 0, 0),
        "p5_4723_math": (20, 20, 0, 0),
        "p5_4724_math": (20, 20, 0, 0),
        "p5_4725_math": (15, 15, 0, 0),
        "p5_3434_math": (28, 28, 0, 0),
        "p4_4503_math": (22, 22, 0, 0),
        "p4_4504_math": (16, 16, 0, 0),
        "p4_4507_math": (17, 17, 0, 0),
        "p4_4510_math": (17, 17, 0, 0),
        "p4_4527_math": (22, 22, 0, 0),
        "p4_4530_math": (20, 20, 0, 0),
        "p4_4533_math": (22, 22, 0, 0),
        "p4_4536_math": (20, 20, 0, 0),
        "p4_4537_math": (13, 13, 0, 0),
        "p4_4539_math": (22, 22, 0, 0),
        "p4_4540_math": (18, 18, 0, 0),
        "p4_4543_math": (13, 13, 0, 0),
        "p3_4321_math": (17, 17, 0, 0),
        "p3_4322_math": (16, 16, 0, 0),
        "p3_4339_math": (20, 20, 0, 0),
        "p3_4345_math": (22, 22, 0, 0),
        "p3_4351_math": (22, 22, 0, 0),
        "p3_4352_math": (12, 12, 0, 0),
        "p3_4354_math": (20, 20, 0, 0),
        "p3_4355_math": (15, 15, 0, 0),
        "p3_4357_math": (22, 22, 0, 0),
        "p3_4358_math": (20, 20, 0, 0),
        "p3_4360_math": (20, 20, 0, 0),
        "p2_4139_math": (23, 23, 0, 0),
        "p2_4151_math": (24, 24, 0, 0),
        "p2_4152_math": (15, 15, 0, 0),
        "p2_4157_math": (21, 21, 0, 0),
        "p2_4158_math": (12, 12, 0, 0),
        "p2_4163_math": (25, 25, 0, 0),
        "p2_4166_math": (20, 20, 0, 0),
        "p2_4167_math": (12, 12, 0, 0),
        "p2_4169_math": (21, 21, 0, 0),
        "p2_4170_math": (12, 12, 0, 0),
        "p2_4172_math": (20, 20, 0, 0),
        "p2_4175_math": (20, 20, 0, 0),
        "p2_4176_math": (17, 17, 0, 0),
        "p2_4178_math": (20, 20, 0, 0),
        "p2_4179_math": (14, 14, 0, 0),
        "p2_4180_math": (20, 20, 0, 0),
        "p1_3987_math": (21, 21, 0, 0),
        "p1_3988_math": (11, 11, 0, 0),
        "p1_3990_math": (20, 20, 0, 0),
        "p1_3991_math": (10, 10, 0, 0),
        "p1_3993_math": (21, 21, 0, 0),
        "p1_3994_math": (6, 6, 0, 0),
        "p1_3996_math": (20, 20, 0, 0),
        "p1_3999_math": (21, 21, 0, 0),
        "p1_4002_math": (20, 20, 0, 0),
        "p1_4005_math": (21, 21, 0, 0),
        "p1_4006_math": (9, 9, 0, 0),
        "p1_4008_math": (20, 20, 0, 0),
        "p1_4009_math": (17, 17, 0, 0),
        "p1_4011_math": (21, 21, 0, 0),
        "p1_4012_math": (11, 11, 0, 0),
        "p1_4014_math": (20, 20, 0, 0),
        "p1_4017_math": (21, 21, 0, 0),
        "p1_4018_math": (9, 9, 0, 0),
        "p1_4019_math": (20, 20, 0, 0),
        "p1_4020_math": (20, 20, 0, 0),
        "p1_4021_math": (9, 9, 0, 0),
        "p1_3538_math": (21, 21, 0, 0),
        "p1_10257_math": (28, 28, 0, 0),
        "p1_11167_math": (23, 23, 0, 0),
        "sut29993_math": (40, 40, 0, 0),
        "sut72892_math": (34, 34, 0, 0),
        "sut72893_math": (34, 34, 0, 0),
        "sut72895_math": (43, 43, 0, 0),
        "sut72901_math": (60, 60, 0, 0),
        "sut72906_math": (51, 51, 0, 0),
        "sut73092_math": (40, 40, 0, 0),
        "sut73100_math": (5, 5, 0, 0),
        "sut73101_math": (6, 6, 0, 0),
        "sut73103_math": (32, 32, 0, 0),
        "sut73106_math": (6, 6, 0, 0),
        "sut73108_math": (20, 20, 0, 0),
        "sut73110_math": (34, 34, 0, 0),
        "sut73112_math": (22, 22, 0, 0),
        "sut73114_math": (37, 37, 0, 0),
        "wichasaman19980_math": (30, 30, 0, 0),
        "wichasaman19981_math": (30, 30, 0, 0),
        "wichasaman19991_math": (30, 30, 0, 0),
        "wichasaman19995_math": (30, 30, 0, 0),
        "wichasaman19996_math": (30, 30, 0, 0),
        "wichasaman19997_math": (30, 30, 0, 0),
        "wichasaman19998_math": (30, 30, 0, 0),
        "wichasaman19999_math": (30, 30, 0, 0),
        "wichasaman20000_math": (30, 30, 0, 0),
        "wichasaman20001_math": (30, 30, 0, 0),
        "wichasaman20002_math": (30, 30, 0, 0),
        "wichasaman20003_math": (30, 30, 0, 0),
        "wichasaman20004_math": (30, 30, 0, 0),
        "wichasaman20005_math": (30, 30, 0, 0),
        "wichasaman20006_math": (30, 30, 0, 0),
        "wichasaman20007_math": (30, 30, 0, 0),
        "wichasaman20008_math": (30, 30, 0, 0),
    }
    actual = {}
    for sheet_id in sheet_ids():
        sheet = load_sheet(sheet_id)
        actual[sheet_id] = (
            len(sheet.items),
            len(solver_modules(sheet)),
            sum(bool(item.generator) for item in sheet.items),
            sum(bool(item.figure_asset) for item in sheet.items),
        )
    assert actual == expected
    # The one deliberate literal total in the suite, and the only number a new
    # slice has to bump. Everything else about a set — its stage, its subject,
    # its filing — is derived and checked structurally, in
    # test_science_stage_registry.py and test_science_curriculum.py. This exists
    # so that a change in the registry's size is never invisible.
    #
    # 737 independently-authored generators, plus 11 curriculum-pinned science successors, 15 staged
    # Phase 3 science-pilot sets, 45 Phase 5 Wave A sets, 262 Wave B sets,
    # 27 sets closing ว 1.1, 228 Wave C sets, 309 Wave D sets, 57 Wave E sets,
    # 15 Wave F sets, 26 Wave G sets, 170 สสวท. ป.1–ม.3 sets (math_p1–p6,
    # math_m1–m3), 20 sets read off drawn diagrams (math_diagrams), and 45
    # สสวท. ม.4–ม.6 sets (math_m4–m6, math_diagrams_hi), 23 sets for book
    # chapters that had none (math_chapters), 14 geometry and chart sets
    # read off drawings (math_diagrams_geo), and 16 third sets for thin topics
    # (math_thin_topics), and 9 ป.1 sets read off pictures of things
    # (math_pictures), ป.1 subtraction within 20, and 5 ป.2–ป.3 picture sets
    # (math_pictures_p2), and 6 second formats for drill-only primary topics
    # (math_formats) and 9 for secondary ones (math_formats_hi), then a ป.3
    # growing-pattern picture and a ม.3 special-angle triangle, and 6 sets read
    # off instruments and icon pictographs (math_measure_pictures), and 6 more
    # picture sets (math_pictures_extra) and 6 in math_pictures_hi, then 10
    # picture sets for the เพิ่มเติม track (math_pictures_add) and 10 harder
    # application sets for it (math_apply_add), and 10 for the พื้นฐาน track
    # (math_apply_basic). Progression sets fell from 124 to 21 when fragmented
    # math topics were consolidated, and to none once every topic had three
    # authored sets. The content audit then added 15 sets for indicators no
    # set taught (math_gaps_primary) and 14 more for primary geometry,
    # fractions and data (math_gaps_shape_data), and 24 secondary sets
    # (math_gaps_secondary). An indicator-by-indicator check then added 8
    # primary and 5 additional-course sets whose topic existed
    # (math_gaps_indicators). 18 application sets then widened the last stage
    # of topics that ended in a bare computation (math_apply_stage), and a
    # three-digit multiplication set smoothed the step to four digits at ป.3.
    # Science Wave E slices 8-10 then added 21 ม.5 sets: chemical equations,
    # the rate of reaction, redox, radioactivity, and acceleration; slices
    # 11-12 added 24 more closing ว 2.2 ม.5: forces, motion and magnetism;
    # slices 13-14 added 21 for ว 2.3 ม.5/1-7: nuclear and renewable energy,
    # waves, resonance and sound; slice 15 added 15 closing ว 2.3 ม.5: uses
    # of sound, colour, electromagnetic waves and communication. Wave F
    # slices 3-4 added 21 ฟิสิกส์เพิ่มเติม 1 sets: motion, forces, work and energy;
    # slices 5-6 added 21 closing ฟิสิกส์เพิ่มเติม 1: centre of mass, momentum,
    # collisions, projectiles, circular motion, history and measurement;
    # slices 7-8 added 21 for ฟิสิกส์เพิ่มเติม 2 ม.5/1-7: oscillation, waves and sound;
    # slices 9-10 added 21 closing ฟิสิกส์เพิ่มเติม 2 (light and colour) and
    # opening ฟิสิกส์เพิ่มเติม 3 (charge, Coulomb's law, electric field);
    # slices 11-12 added 21 more ฟิสิกส์เพิ่มเติม 3: capacitors to magnetic force;
    # slices 13-14 added 21 closing ฟิสิกส์เพิ่มเติม 3 and opening ฟิสิกส์เพิ่มเติม 4 (heat);
    # slices 15-16 added 21 more ฟิสิกส์เพิ่มเติม 4: elasticity to Bohr's atom;
    # slices 17-18 added 24 closing ฟิสิกส์เพิ่มเติม: photoelectric to particle physics;
    # slices 19-20 added 21 opening เคมีเพิ่มเติม: atomic models to ionic bonds;
    # slices 21-22 added 21 more: ionic and covalent compounds and bond energy;
    # slices 23-24 added 21 more: shape, forces, network solids, metals, gas laws;
    # slices 25-26 added 21 more: the rest of the gas laws and opening organic chemistry;
    # slices 27-28 added 21 more: naming, isomers, properties, reactions and polymers;
    # slices 29-30 added 21 more: polymer structure and waste, and stoichiometry;
    # slices 31-32 added 21 more: limiting reagent, percent yield and reaction rates;
    # slices 33-34 added 21 more: rate graphs and chemical equilibrium;
    # slices 35-36 added 21 more: equilibrium at work and acids and bases;
    # slices 37-38 added 21 more: titration, buffers and redox;
    # slices 39-40 added 21 more: electrochemistry and lab safety;
    # slices 41-42 added 21 more: units, the mole, formulas and concentration;
    # slices 43-44 added 21 more: finishing chemistry and opening additional biology;
    # slices 45-46 added 21 more: biomolecules, enzymes, the microscope and cells;
    # slices 47-48 added 21 more: transport, cell division, respiration and Mendel;
    # slices 49-50 added 21 more: beyond Mendel, DNA, protein synthesis and mutation;
    # slices 51-52 added 21 more: gene technology, evolution, populations and biodiversity;
    # slices 53-54 added 21 more: early life, groups, naming, keys and plant anatomy;
    # slices 55-56 added 21 more: leaf, water, nutrients, phloem and photosynthesis;
    # slices 57-58 added 21 more: C4 and CAM, limiting factors, flowers, seeds and hormones;
    # slices 59-60 added 21 more: plant responses, digestion and gas exchange;
    # slices 61-62 added 21 more: breathing volumes, circulation, the heart and blood;
    # slices 63-64 added 21 more: lymph, immunity, excretion and the kidney;
    # slices 65-66 added 21 more: kidney disease and the nervous system;
    # slices 67-68 added 21 more: senses, movement, bones and muscles, reproduction;
    # slices 69-70 added 21 more: gametes, embryos, hormones, behaviour and energy flow;
    # slices 71-72 added 21 more: biomagnification, cycles, biomes, succession and populations;
    # slices 73-74 added 21 more: water, air, soil, forests, wildlife, the Earth's layers and drift;
    # slices 75-76 added 21 more: plate boundaries, rock history, volcanoes, quakes, tsunamis, minerals, rocks;
    # slices 77-78 added 21 more: fossil fuels, maps, sunlight, energy balance and the winds;
    # slices 79-80 added 21 more: ocean layers and currents, air stability, fronts and climate change;
    # slices 81-82 added 21 more: weather maps, forecasting, the early universe, the galaxy and star birth;
    # slices 83-84 added 21 more: magnitude, colour, parallax, the H-R diagram, orbits and solar storms;
    # slices 85-86 added 21 more: the celestial sphere, time, elongation, space exploration and stargazing.
    # The sheet bank's knowledge pass then added 91 math sets for units no set
    # practised (the 20 math_bank_* modules; see SHEET_DIGESTION_PLAN.md).
    # Wave I added 12 for the four indicators the task queue found with no set,
    # and the 2564 สอวน. sheet 30 more (one per question).
    # Geography (ส 5) then arrived as a subject of its own with 33 sets, and a
    # second wave added 16 (weather, seasons, Thailand's regions, continents),
    # and a third 11 (waste, livelihoods, economic location, landforms, population).
    # A fourth wave brought each geography unit to a full three stages: 20 more.
    # The coverage audit then added 54 for the 31 geography indicators no set
    # taught: 18 units of three stages, ป.1 to ม.4-6.
    # Process skills, until then only at ม.1, gained a three-stage unit at each
    # of ป.4, ป.5, ป.6, ม.2 and ม.3. Then three diagram sets: Earth's interior,
    # a food web and a cell, each read from a drawn picture; then four more:
    # a soil profile, the water cycle, a flower and a food chain; then the rock
    # cycle, plate boundaries, the heart and the digestive system; then the
    # airway and lungs, a plant's organs, and rock layers with their fossils.
    # Local math variety and original olympiad practice add another 118 sets.
    # The national สอวน. maths papers 2547–2557 and 2562 add 204 more, one per
    # question; the 2563–2567 papers reuse sets that were already registered.
    # The สอวน. physics camp-selection papers 2560–2562 add 86, one per question.
    # Five more ม.2 parallel-line sets: a bend, a triangle, angles in x, the converse and the reasons.
    # 36 more ม.2 sets so every unit has at least ten: factorising, congruence, reasoning, volume, Pythagoras,
    # real numbers, statistics, transformations and one more parallel-line set.
    # 47 more so every ม.2 unit has at least fifteen.
    # 48 more ม.1 sets so every ม.1 unit has at least ten.
    # 55 more ม.1 sets so every ม.1 unit has at least fifteen.
    # Nine Primary 2 sets from the first text-layer school-paper batch.
    # Seven Primary 1 applications from the next text-layer batch.
    # Four more Primary 1 gaps from the next four bank papers.
    # Nine Primary 2 division, mixed-operation and chart applications.
    # Ten Primary 5 applications from geometry and percentage papers.
    # Three Primary 1 measurement applications from a comprehension paper.
    # Four Primary 1 arithmetic equivalence applications from a skills paper.
    # Two Primary 2 place-value and ordering applications from a bank paper.
    # Two Primary 1 closest-weight and negative-comparison applications.
    # Four Primary 3 money and multi-step applications from a bank paper.
    # Eleven Primary 4/5 time, budget and measurement applications.
    # Twelve Primary 2 / Secondary 3 measurement, systems and solid applications.
    # The สอวน. physics camp-selection papers 2564 and 2565 add 30 more each, 2566 28,
    # 2567 16, 2568 25 and 2569 30. The national physics olympiad papers
    # (TPhO 2545–2565) add the rest of the physics branch's 559.
    # POSN chemistry 2560, 2561 and 2562 add 70, 75 and 66 reviewed sets.
    # TPhO 2566 first mechanics wave adds nine generators.
    # Faraday-effect wave adds twelve generators.
    # Quantum-capacitance wave adds thirteen generators.
    # Slinky/coupled-pendulum laboratory adds fourteen generators.
    # First TPhO 2567 piston wave adds eleven generators.
    # Z-pinch adds nine generators.
    # Salesian 4871 ข้อ 4 adds the triangle-kind statements set.
    # TPhO 2567 properties of matter adds thirteen generators.
    # TPhO 2567 rolling-friction laboratory adds eleven generators.
    # POSN 2562 chemistry written questions 67-75 add nine sets.
    # TPhO 2569 heat-engine power adds eight generators.
    # TPhO 2569 graphene electron flow adds nine generators.
    # TPhO 2569 boomerang adds ten generators.
    # TPhO 2569 semiconductor laboratory adds ten generators.
    # วิชาสามัญ คณิตศาสตร์ wave 1 adds two sets (magic square, HCF/LCM pairs),
    # wave 2 one (m with n/(n − m) a whole number).
    # POSN 2560 biology waves 1 to 13 add ten each.
    # PAT 1 wave 1 adds three (linear programming, two-price counts, adjugates),
    # wave 2 one (colour rows), wave 3 two (digit conditions, squares adding to 0),
    # wave 4 two (roots of different index, sin x cos x), wave 5 two (integer triples,
    # remainder conditions), wave 6 one (powers equal to 1).
    assert len(REGISTRY) == 6320
