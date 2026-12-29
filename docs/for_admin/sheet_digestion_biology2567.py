"""Idempotently write the POSN 2567 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2567.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-67-biology.pdf"
SHA256 = "c23c53cfc6c037d8"
SHEET = "posn2567_biology"
TOTAL = 100
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "plant-and-animal-cells-dividing", "การแบ่งเซลล์พืชและเซลล์สัตว์", "การแบ่งเซลล์",
        "Which statement about two micrographs of dividing cells, one plant and one animal, is right.", "Two micrographs in anaphase: A with a wall, B with asters.",
        "เซลล์พืชมีผนังเซลล์และพลาสทิด แบ่งไซโทพลาซึมด้วย cell plate เซลล์สัตว์มีเซนโทรโซม และเยื่อหุ้มเซลล์คอดเข้าหากัน",
        ("ดูผนังเซลล์และเซนโทรโซม", "ดูระยะของโครโมโซมหรือนิวเคลียส"),
        "Recast on four original drawings."),
    2: (2, "organelles-of-a-growing-seedling", "ออร์แกเนลล์ในต้นกล้า", "โครงสร้างของเซลล์",
        "Which statement about maize grown a week in the dark and then in light is wrong.", "",
        "เมล็ดที่กำลังงอกมี glyoxysome ใบที่โตในที่มืดมี etioplast เมื่อได้รับแสงจึงเปลี่ยนเป็นคลอโรพลาสต์ที่มีกรานา",
        ("นับเยื่อหุ้มออร์แกเนลล์", "ดูโครงสร้างภายใน", "จับคู่กับระยะของต้นกล้า"),
        "Recast on four original drawings."),
    3: (2, "what-happens-in-glycolysis", "ปฏิกิริยาในไกลโคลิซิส", "การหายใจระดับเซลล์",
        "Which kind of reaction does not occur in glycolysis.", "",
        "ไกลโคลิซิสใช้ ATP 2 โมเลกุล สร้าง ATP 4 โมเลกุลและ NADH ได้ไพรูเวต 3 คาร์บอน ยังไม่มีการปล่อยคาร์บอนไดออกไซด์",
        ("นับคาร์บอนของสารแต่ละขั้น", "ดู ATP NADH และคาร์บอนไดออกไซด์"),
        "Recast on an original pathway."),
    4: (2, "carbon-counts-in-the-krebs-cycle", "สารตัวกลางใน Krebs cycle", "การหายใจระดับเซลล์",
        "Which Krebs cycle intermediate has five carbon atoms.", "",
        "citrate มี 6 คาร์บอน α-ketoglutarate มี 5 คาร์บอน succinate และ oxaloacetate มี 4 คาร์บอน",
        ("นับอะตอมคาร์บอนทั้งหมด", "ดูหมู่คีโตและหมู่คาร์บอกซิล"),
        "Recast on four original molecular models."),
    5: (3, "net-atp-from-one-glucose", "ATP สุทธิจากกลูโคส", "การหายใจระดับเซลล์",
        "How many ATP are gained from one glucose by glycolysis and alcohol fermentation.", "",
        "การหมักได้ ATP สุทธิ 2 โมเลกุลต่อกลูโคส เพราะไกลโคลิซิสใช้ 2 และสร้าง 4 ส่วนการหายใจแบบใช้ออกซิเจนได้ราว 30 ถึง 32",
        ("นับ ATP ที่ใช้", "นับ ATP ที่สร้าง", "ลบกัน แล้วดูผลิตภัณฑ์"),
        "The aerobic panel uses 30 net, the lower of the two usual textbook values."),
    6: (3, "amino-acids-as-fuel", "การเปลี่ยนแปลงของกรดแอมิโน", "การหายใจระดับเซลล์",
        "What is done first to an amino acid before it is used in cell respiration.", "",
        "กรดแอมิโนต้องถูกตัดหมู่แอมิโนออกก่อน จากนั้นโครงคาร์บอนจึงเข้าสู่ไกลโคลิซิสหรือ Krebs cycle",
        ("หาหมู่ที่หายไปหรือเพิ่มมา", "ตั้งชื่อปฏิกิริยาตามโมเลกุลที่หลุดออก"),
        "Recast on an original diagram."),
    7: (3, "chromatids-in-a-bivalent", "โครโมโซมในการแบ่งเซลล์แต่ละระยะ", "การแบ่งเซลล์แบบไมโอซิส",
        "Which statement about a micrograph of prophase I is wrong.", "Micrograph of paired chromosomes in prophase I.",
        "เมื่อโครโมโซมคู่เหมือนเข้าคู่กัน แต่ละคู่มี 4 โครมาทิด ไมโอซิส II มีโครโมโซมครึ่งชุดที่ยังมี 2 โครมาทิด",
        ("นับโครงสร้างในเซลล์", "นับโครมาทิดต่อโครงสร้าง", "เทียบกับจำนวน 2n"),
        "Recast on four original cells with 2n = 6."),
    8: (3, "bonds-that-fold-a-protein", "พันธะที่รักษารูปร่างของโปรตีน", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which bond matters least in folding a protein into its three-dimensional shape.", "",
        "โปรตีนม้วนพับด้วยพันธะไฮโดรเจน พันธะไดซัลไฟด์ และแรงระหว่างหมู่ที่ไม่ชอบน้ำ พันธะเอสเทอร์พบในไขมัน",
        ("หาสายพอลิเพปไทด์ในภาพ", "ดูอะตอมที่เชื่อมระหว่างสาย"),
        "Recast on four original drawings."),
    9: (3, "polysaccharides-of-walls-and-stores", "พอลิแซ็กคาไรด์ในพืชและสัตว์", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which structure is the main material of the wall around a cell holding amyloplasts.", "Scanning electron micrograph with A on a grain and B on the wall; four sugar chains.",
        "เซลลูโลสเป็นสายตรงที่กลูโคสพลิกสลับด้าน แป้งมีกลูโคสหันด้านเดียวกัน amylopectin มีกิ่ง ไคทินมีหมู่ N-acetyl",
        ("ดูทิศของหมู่ข้าง", "ดูกิ่งและหมู่ที่มีไนโตรเจน"),
        "Recast on four original chains."),
    10: (4, "which-way-across-the-membrane", "รูปแบบการลำเลียงผ่านเยื่อหุ้มเซลล์", "การลำเลียงสารผ่านเซลล์",
        "Which two of four statements about crossing the cell membrane are right.", "",
        "สารที่ละลายในลิพิดแพร่ผ่านได้เอง ไอออนแพร่ผ่านโปรตีน การลำเลียงทวนความเข้มข้นต้องใช้ ATP หรือเกรเดียนต์ของสารอื่น",
        ("ดูว่าผ่านโปรตีนหรือชั้นลิพิด", "เทียบความเข้มข้นสองด้าน", "หาแหล่งพลังงาน"),
        "Recast on four original drawings."),
    11: (4, "shades-of-a-wheat-grain", "สีเมล็ดข้าวสาลีที่ควบคุมด้วยยีนหลายคู่", "พอลิยีน",
        "The chance of a white grain from AaBbCc crossed with AaBbCc, when red alleles add up.", "",
        "ลักษณะที่ควบคุมด้วยยีนหลายคู่แปรผันต่อเนื่อง โอกาสได้ลูกที่ไม่มีแอลลีลเด่นเลยคือผลคูณของโอกาสจากแต่ละคู่",
        ("หาโอกาสได้แอลลีลด้อยสองตัวในแต่ละคู่", "คูณโอกาสของทุกคู่"),
        "Recast on four computed charts."),
    12: (4, "colour-blindness-from-parents", "การถ่ายทอดตาบอดสี", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "What children a homozygous normal-sighted woman and a colour-blind man have.", "",
        "ตาบอดสีเป็นลักษณะด้อยบนโครโมโซม X ลูกชายเป็นตามแม่ ลูกสาวของพ่อตาบอดสีได้แอลลีลด้อยอย่างน้อยหนึ่งตัวทุกคน",
        ("เขียนโครโมโซมเพศของพ่อแม่", "แยกคิดลูกชายกับลูกสาว"),
        "Option ง says half of the daughters carry; in fact all do. It is the only option with every child seeing normally."),
    13: (4, "gout-in-sons-and-daughters", "ลักษณะที่ขึ้นกับอิทธิพลของเพศ", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "The chance that two Gg parents have a son with gout, a sex-influenced trait.", "",
        "ลักษณะที่ขึ้นกับอิทธิพลของเพศแสดงออกต่างกันในชายและหญิงที่มีจีโนไทป์เดียวกัน ต้องคูณโอกาสได้เพศนั้นด้วย",
        ("หาจีโนไทป์ของลูก", "ตัดสินการแสดงออกแยกตามเพศ", "คูณโอกาสได้ลูกชาย"),
        "Recast on four Punnett tables."),
    14: (5, "traits-limited-to-one-sex", "แบบแผนการถ่ายทอดจากพันธุประวัติ", "การถ่ายทอดลักษณะบนโครโมโซมเพศ",
        "How early puberty is inherited in a family where only men show it and fathers pass it to sons.", "Five-generation pedigree; only men affected, with father-to-son passing.",
        "ถ้าพ่อถ่ายทอดลักษณะให้ลูกชายได้ ยีนไม่อยู่บนโครโมโซม X ถ้าพบในเพศเดียวแต่หญิงส่งต่อได้ แสดงว่าลักษณะจำกัดตามเพศ",
        ("หาคู่พ่อกับลูกชายที่มีลักษณะ", "ดูเพศของผู้ที่มีลักษณะ", "ดูว่าแม่ที่ไม่มีลักษณะส่งต่อได้หรือไม่"),
        "Recast on four original pedigrees."),
    15: (5, "painkillers-and-the-stomach", "ยาแก้อักเสบกับผนังกระเพาะอาหาร", "ระบบย่อยอาหาร",
        "Which two effects non-steroidal anti-inflammatory drugs have on the gut.", "",
        "ยาแก้อักเสบที่ไม่ใช่สเตอรอยด์ยับยั้งการสร้าง prostaglandin เมือกและไบคาร์บอเนตจึงลดลง กรดทำลายเยื่อบุกระเพาะได้",
        ("ดูชั้นเมือก", "ดูเยื่อบุและปริมาณกรด"),
        "Recast on four original drawings."),
    16: (5, "parts-of-an-insects-gut", "ทางเดินอาหารของแมลง", "ระบบย่อยอาหาร",
        "Which statement about animal digestive tracts is right.", "",
        "อาหารของแมลงผ่านกระเพาะพักอาหาร proventriculus ที่บดอาหาร แล้วไปย่อยและดูดซึมที่ทางเดินอาหารส่วนกลาง",
        ("ไล่ตามทิศทางของอาหาร", "จับคู่รูปร่างกับหน้าที่"),
        "Recast on one original drawing."),
    17: (5, "organs-that-make-digestive-enzymes", "อวัยวะที่สร้างเอนไซม์ย่อยอาหาร", "ระบบย่อยอาหาร",
        "Which organs' enzymes are needed to digest sticky rice and grilled pork.", "",
        "ต่อมน้ำลาย กระเพาะอาหาร ตับอ่อน และลำไส้เล็กสร้างเอนไซม์ย่อยอาหาร ตับสร้างน้ำดีซึ่งไม่ใช่เอนไซม์",
        ("แยกสารอาหารในมื้อนั้น", "จับคู่สารอาหารกับอวัยวะที่สร้างเอนไซม์"),
        "Recast on one original drawing."),
    18: (5, "blood-gases-that-drive-breathing", "แก๊สในเลือดกับการหายใจ", "การแลกเปลี่ยนแก๊ส",
        "What makes someone who starts to run breathe faster and deeper.", "",
        "คาร์บอนไดออกไซด์ที่เพิ่มขึ้นทำให้เลือดเป็นกรดมากขึ้น และกระตุ้นศูนย์ควบคุมการหายใจ ออกซิเจนมีผลมากเมื่อต่ำกว่าราว 60 mmHg",
        ("อ่านคาร์บอนไดออกไซด์", "อ่านออกซิเจน", "เทียบกับช่วงปกติ"),
        "In healthy runners the average arterial carbon dioxide barely rises; the paper, like school texts, gives carbon dioxide as the trigger."),
    19: (6, "enzymes-behind-blood-groups", "เอนไซม์กับแอนติเจนหมู่เลือด", "ระบบหมุนเวียนเลือด",
        "Which of two sugar-adding enzymes a person of blood group AB makes.", "",
        "แอลลีล A สร้าง GTA แอลลีล B สร้าง GTB คนหมู่ AB มีทั้งสองเอนไซม์ คนหมู่ O ไม่มีเอนไซม์ที่ทำงานได้",
        ("ดูน้ำตาลปลายสาย", "จับคู่น้ำตาลกับเอนไซม์"),
        "Recast on four original cells."),
    20: (6, "oxygen-pressure-at-an-air-sac", "ความดันย่อยของออกซิเจนที่ถุงลม", "การแลกเปลี่ยนแก๊ส",
        "The oxygen pressures in an air sac and at the two ends of its capillary.", "Air sac over a capillary with three blanks for oxygen pressure.",
        "เลือดที่มาถึงปอดมีออกซิเจนราว 40 mmHg ถุงลมราว 104 mmHg เลือดที่ออกจากปอดจึงใกล้เคียง 104 mmHg",
        ("หาทิศทางการไหลของเลือด", "เทียบความดันย่อยกับถุงลม"),
        "Recast on one original drawing."),
    21: (6, "how-vitamins-cross-the-gut", "การดูดซึมวิตามินที่ลำไส้เล็ก", "ระบบย่อยอาหาร",
        "Which vitamin can leave the small intestine without a chylomicron.", "",
        "วิตามิน A D E K ละลายในไขมัน จึงไปกับ chylomicron ทางหลอดน้ำเหลือง วิตามิน B และ C ละลายน้ำ จึงเข้าหลอดเลือดฝอย",
        ("แยกวิตามินตามการละลาย", "ดูการห่อเป็น chylomicron", "ดูหลอดที่สารออกไป"),
        "The paper says vitamin B travels in the lymph; it mostly enters the blood. ข is still the only vitamin that needs no chylomicron."),
    22: (6, "when-a-flytrap-closes", "การหุบของกาบหอยแครง", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about the Venus flytrap is right.", "Photograph of a flytrap rosette.",
        "กาบหอยแครงหุบเมื่อขนถูกแตะอย่างน้อยสองครั้งในเวลาใกล้กัน เป็น thigmonasty และช่วยลดการเสียพลังงานโดยเปล่าประโยชน์",
        ("นับจำนวนการกระตุ้น", "ดูว่าฝาหุบแค่ไหน", "ดูว่ามีเอนไซม์หรือไม่"),
        "Recast on four original drawings."),
    23: (6, "what-makes-a-cutting-root", "สารเร่งรากของกิ่งปักชำ", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about plant growth regulators is wrong.", "",
        "auxin ความเข้มข้นพอเหมาะกระตุ้นการเกิดราก ถ้าสูงเกินไปจะยับยั้ง cytokinin ชักนำให้เกิดยอด",
        ("ดูชนิดและปริมาณสาร", "นับรากและยอด", "เทียบกับชุดควบคุม"),
        "Recast on four original drawings; the counts are illustrative."),
    24: (7, "short-day-and-long-day-plants", "ช่วงวันกับการออกดอก", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about flowering in Maryland Mammoth tobacco and henbane is wrong.", "Light and dark bars around a 14-hour line, with plants in flower or in leaf.",
        "พืชวันสั้นออกดอกเมื่อกลางวันสั้นกว่าช่วงวันวิกฤต พืชวันยาวออกดอกเมื่อกลางวันยาวกว่าช่วงวันวิกฤต",
        ("เทียบช่วงแสงกับช่วงวันวิกฤต", "ดูว่าออกดอกหรือไม่"),
        "Recast on four original drawings, with the paper's 14-hour line for both plants."),
    25: (7, "plant-hormones-in-pairs", "ฮอร์โมนพืชที่เสริมหรือต้านกัน", "ฮอร์โมนพืชและการตอบสนอง",
        "Which statement about pairs of plant hormones is wrong.", "",
        "auxin กับ gibberellin เสริมกันในการยืดของลำต้น auxin ต้าน cytokinin ในการแตกกิ่ง gibberellin ต้าน abscisic acid ในการงอก",
        ("ระบุกระบวนการ", "ดูผลของฮอร์โมนแต่ละชนิด", "ตัดสินว่าเสริมหรือต้านกัน"),
        "Recast on four original drawings."),
    26: (7, "reading-a-halved-flower", "ชนิดของดอกไม้", "การสืบพันธุ์ของพืชดอก",
        "Which statement comparing pairs of familiar flowers is right.", "",
        "ดอกสมบูรณ์มีครบสี่วง ดอกไม่สมบูรณ์ขาดบางวง ตำแหน่งรังไข่และจำนวนเกสรเพศเมียใช้จำแนกดอกได้",
        ("หารังไข่", "ดูตำแหน่งเทียบกับวงกลีบ", "นับเกสรเพศเมียและดูเกสรเพศผู้"),
        "Recast on four original drawings; pistil counts are illustrative."),
    27: (8, "signals-inside-a-grain", "การงอกของเมล็ดธัญพืช", "การสืบพันธุ์ของพืชดอก",
        "Which statement about the germination of a grain is wrong.", "Four stages of a germinating grain with GA, amylase and sugar.",
        "เมล็ดดูดน้ำก่อน (imbibition) เอ็มบริโอจึงหลั่ง gibberellin ชั้น aleurone สร้าง α-amylase ย่อยแป้งในเอนโดสเปิร์มเป็นน้ำตาล",
        ("หาจุดเริ่มของ GA", "หาชั้นที่หลั่งเอนไซม์", "ตามน้ำตาลกลับไปที่เอ็มบริโอ"),
        "Recast on one original drawing."),
    28: (8, "where-the-edible-part-came-from", "ส่วนที่รับประทานของผลไม้", "การสืบพันธุ์ของพืชดอก",
        "Which statement about the parts of the flower that fruits and seeds grow from is right.", "",
        "ผนังรังไข่เจริญเป็นผนังผล ออวุลเจริญเป็นเมล็ด เนื้อลำไยเป็น aril เนื้อสตรอเบอรีเป็นฐานรองดอก เนื้อมะพร้าวเป็นเอนโดสเปิร์ม",
        ("หาเมล็ด", "ดูว่าส่วนนั้นอยู่ชั้นใด", "โยงกลับไปหาส่วนของดอก"),
        "Option ง (longan flesh from the ovule) is close, as the aril grows from the ovule's stalk; ก is right without argument."),
    29: (8, "two-generations-of-a-plant", "วัฏจักรชีวิตแบบสลับของพืช", "ความหลากหลายของสิ่งมีชีวิต",
        "Which statement about a plant life cycle diagram is wrong.", "Life cycle with sporophyte, spore, gametophyte, egg, sperm and zygote.",
        "มอสมี gametophyte เด่น เฟิร์น สน และพืชดอกมี sporophyte เด่น การปฏิสนธิซ้อนพบเฉพาะในพืชดอก",
        ("เทียบขนาดระยะ n กับ 2n", "ดูว่าระยะ n อยู่อิสระหรือไม่", "ดูการสร้างเมล็ด"),
        "Recast on four original drawings."),
    30: (8, "relay-station-of-the-brain", "ศูนย์รวมกระแสประสาทในสมอง", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which part of the brain gathers signals and sends them on to the right region.", "",
        "ทาลามัสรวมและแยกส่งกระแสประสาท ไฮโพทาลามัสรักษาดุลยภาพและควบคุมต่อมใต้สมอง เซรีเบลลัมควบคุมการทรงตัว",
        ("หาต่อมใต้สมองเป็นจุดอ้างอิง", "ไล่ขึ้นไปหาไฮโพทาลามัสและทาลามัส"),
        "Recast on one original drawing."),
    31: (8, "poisons-at-the-nerve-muscle-junction", "สารพิษที่รอยต่อประสาทกับกล้ามเนื้อ", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which is not a sign of botulinum poisoning.", "",
        "botulinum toxin ยับยั้งการหลั่ง acetylcholine กล้ามเนื้อจึงอ่อนแรง หนังตาตก กลืนลำบาก และหายใจลำบาก ไม่ใช่อาการเกร็ง",
        ("ดูการหลั่งสาร", "ดูตัวรับ", "ดูการสลายสาร แล้วโยงกับการหดตัวของกล้ามเนื้อ"),
        "Recast on four original drawings."),
    32: (8, "where-dopamine-is-made", "แหล่งสร้างสารสื่อสารในสมอง", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which substance runs low in Parkinson's disease.", "",
        "โรคพาร์คินสันเกิดจากเซลล์สร้าง dopamine ใน substantia nigra เสื่อม ต่อมไพเนียลสร้าง melatonin กลุ่มเซลล์ raphe สร้าง serotonin",
        ("ระบุสารที่ลดลง", "หาตำแหน่งเซลล์ที่สร้างสารนั้น"),
        "Recast on one original drawing."),
    33: (8, "animals-with-head-ganglia", "ระบบประสาทของสัตว์ไม่มีกระดูกสันหลัง", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which list holds only animals with ganglia in the head.", "",
        "ไฮดรามีร่างแหประสาท ดาวทะเลมีวงแหวนประสาท สัตว์ที่มีสมมาตรด้านข้าง เช่น พลานาเรีย ไส้เดือน และแมลง มีปมประสาทที่หัว",
        ("ดูสมมาตรของร่างกาย", "หาปมประสาทที่หัว", "ดูแนวเส้นประสาท"),
        "Recast on four original drawings."),
    34: (9, "neurotransmitter-or-hormone", "สารสื่อประสาทกับฮอร์โมน", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which of four substances is not a neurotransmitter.", "",
        "สารสื่อประสาทหลั่งจากปลายประสาทข้ามช่องไซแนปส์ ฮอร์โมนไปตามเลือด cortisone เป็นฮอร์โมนสเตอรอยด์จากต่อมหมวกไตส่วนนอก",
        ("ดูชนิดเซลล์ที่หลั่ง", "ดูเส้นทางของสาร", "ดูตำแหน่งตัวรับ"),
        "Recast on four original drawings."),
    35: (9, "light-that-rods-and-cones-absorb", "เซลล์รูปแท่งและเซลล์รูปกรวย", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which statement about human vision is wrong.", "",
        "เซลล์รูปกรวยมีสามกลุ่ม ไวต่อแสงสีแดง เขียว และน้ำเงิน เซลล์รูปแท่งมีโรดอพซินและไวแสงมากกว่า",
        ("แยกเส้นประออกก่อน", "อ่านยอดของแต่ละเส้น", "เทียบกับสีของแสง"),
        "Recast on an original graph; the curves are smooth shapes set at published peak wavelengths."),
    36: (9, "which-papillae-hold-taste-buds", "ปุ่มลิ้นและตุ่มรับรส", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "Which statement about human taste is right.", "",
        "ปุ่มลิ้นรูปเส้นด้ายไม่มีตุ่มรับรส ตุ่มรับรสมีเซลล์รับรส เซลล์ค้ำจุน และเซลล์ฐาน กระแสประสาทไปตามเส้นประสาทสมองคู่ที่ 7 และ 9 เป็นหลัก",
        ("หาตุ่มรับรส", "ดูตำแหน่งของตุ่ม", "ดูรูปร่างปุ่มลิ้น"),
        "Nerve X also carries a little taste from the throat; ง names the two main nerves."),
    37: (9, "what-sets-off-a-receptor", "ชนิดของหน่วยรับความรู้สึก", "ระบบประสาทและอวัยวะรับความรู้สึก",
        "What kind of receptor hears sound in the inner ear.", "",
        "เซลล์ขนในคอเคลียถูกกระตุ้นเมื่อขนเอน จึงเป็นหน่วยรับแรงกล เซลล์รับรสเป็นหน่วยรับสารเคมี เซลล์รูปแท่งเป็นหน่วยรับแสง",
        ("หาสิ่งกระตุ้นในภาพ", "จับคู่กับชนิดของหน่วยรับ"),
        "Recast on four original drawings."),
    38: (9, "cells-and-things-that-are-not", "ไวรัส แบคทีเรีย ไวรอยด์ และพริออน", "ความหลากหลายของสิ่งมีชีวิต",
        "Which statement about viruses, bacteria, viroids and prions is right.", "",
        "ไวรัสมีกรดนิวคลีอิกและโปรตีนแต่ไม่ใช่เซลล์ ไวรอยด์เป็น RNA เปล่าก่อโรคในพืช พริออนเป็นโปรตีน แบคทีเรียเป็นเซลล์",
        ("หากรดนิวคลีอิก", "หาโปรตีน", "ดูว่ามีเยื่อหุ้มและไรโบโซมหรือไม่"),
        "Recast on four original drawings."),
    39: (9, "what-all-protists-share", "ลักษณะของโพรทิสต์", "ความหลากหลายของสิ่งมีชีวิต",
        "Which two of four statements about protists are right.", "",
        "โพรทิสต์ทุกชนิดเป็นยูแคริโอตจึงมีเยื่อหุ้มนิวเคลียส ไม่มีเนื้อเยื่อแท้จริง บางชนิดไม่มีไมโทคอนเดรียที่ใช้หายใจ",
        ("แยกข้อที่กล่าวว่าทุกชนิด", "หาตัวอย่างที่ขัดแย้ง"),
        "Statement 4 is also true of some plastids, but no option pairs it with 1 or 3."),
    40: (10, "forms-that-fungi-take", "รูปแบบของฟังไจ", "ความหลากหลายของสิ่งมีชีวิต",
        "Which two of four statements about fungi are right.", "",
        "ฟังไจมีทั้งเซลล์เดี่ยวและเส้นใย ไคทริดมีสปอร์ที่มีแฟลเจลลัม ราน้ำไม่ใช่ฟังไจ ปมรากถั่วมีแบคทีเรียไรโซเบียม",
        ("ดูรูปแบบของเซลล์", "ดูสปอร์", "ดูความสัมพันธ์กับราก"),
        "Recast on four original drawings."),
    41: (10, "branches-of-vascular-plants", "กลุ่มของพืชมีท่อลำเลียง", "ความหลากหลายของสิ่งมีชีวิต",
        "Which statement about tracheophytes is wrong.", "",
        "ไลโคไฟต์มี microphyll เฟิร์นมี megaphyll และสร้างสปอร์ spermatophytes สร้างเมล็ด แบ่งเป็นพืชเมล็ดเปลือยและพืชดอก",
        ("ดูเส้นใบ", "ดูว่าสร้างสปอร์หรือเมล็ด", "ดูว่าเมล็ดมีผลหุ้มหรือไม่"),
        "Recast on four original drawings."),
    42: (10, "mouth-first-or-anus-first", "การเกิดช่องปากและทวารหนัก", "ความหลากหลายของสิ่งมีชีวิต",
        "Which list holds only animals whose mouth forms before the anus.", "",
        "โพรโทสโตม เช่น หอย แมลง และแอนเนลิด เกิดปากก่อน ดิวเทอโรสโตม เช่น ดาวทะเล เพรียงหัวหอม และสัตว์มีกระดูกสันหลัง เกิดทวารหนักก่อน",
        ("หาช่องที่เปิดก่อน", "ดูว่าเจริญเป็นปากหรือทวารหนัก", "จัดสัตว์เข้ากลุ่ม"),
        "Insects do not show spiral cleavage, so the stems name molluscs and annelids for it."),
    43: (10, "layers-cavities-and-notochords", "ชั้นเนื้อเยื่อ ช่องลำตัว และโนโทคอร์ด", "ความหลากหลายของสิ่งมีชีวิต",
        "Which statement about germ layers, symmetry, body cavities and notochords is right.", "",
        "ไฮดรามีเนื้อเยื่อสองชั้น หนอนตัวแบนมีสามชั้นแต่ไม่มีช่องลำตัว ไส้เดือนมีช่องลำตัวแท้ สัตว์กลุ่มคอร์เดตมี notochord",
        ("นับชั้นเนื้อเยื่อ", "หาช่องลำตัว", "หา notochord"),
        "Recast on four original sections."),
    44: (10, "how-animals-lose-nitrogen", "อวัยวะขับถ่ายของสัตว์", "ระบบขับถ่าย",
        "Which row of a table of animals, nitrogen wastes and organs is wrong.", "",
        "พลานาเรียใช้เฟลมเซลล์ ผึ้งใช้หลอดมัลพิเกียนขับกรดยูริก ไส้เดือนใช้เมทาเนฟริเดียม ปลากระดูกแข็งกำจัดแอมโมเนียผ่านเหงือกเป็นหลัก",
        ("ระบุชนิดของเสีย", "ดูโครงสร้างอวัยวะ", "จับคู่กับสัตว์"),
        "Earthworms release both ammonia and urea; the plate follows the paper's urea."),
    45: (10, "where-the-nephron-takes-things-back", "บริเวณที่ดูดกลับสารในหน่วยไต", "ระบบขับถ่าย",
        "Which statement about reabsorption in the kidney is right.", "",
        "กลูโคสและกรดแอมิโนดูดกลับที่ท่อขดส่วนต้น ยูเรียดูดกลับที่ท่อรวมได้ ไฮโดรเจนคาร์บอเนตดูดกลับหลายช่วงของท่อ",
        ("ไล่ท่อทีละช่วง", "ดูช่วงที่ดูดกลับ", "จับคู่กับสาร"),
        "The thin descending limb takes back little bicarbonate, so the plate leaves it plain and the stem says nearly the whole tubule."),
    46: (11, "when-blood-gets-too-concentrated", "การรักษาดุลยภาพของน้ำ", "ระบบขับถ่าย",
        "How the body answers when the blood becomes more concentrated.", "",
        "เมื่อเลือดเข้มข้นขึ้น osmoreceptor ในไฮโพทาลามัสถูกกระตุ้น ต่อมใต้สมองส่วนหลังหลั่ง ADH มากขึ้น ท่อรวมดูดน้ำกลับมากขึ้น",
        ("หาตัวรับรู้", "ตามฮอร์โมน", "ดูผลที่ไต"),
        "Recast on one original drawing."),
    47: (11, "how-kidneys-steady-blood-acidity", "ไตกับสมดุลกรดเบส", "ระบบขับถ่าย",
        "Which statement about the kidneys and the acidity of blood is wrong.", "",
        "เมื่อเลือดเป็นกรด ไตขับ H⁺ และ NH₄⁺ และส่ง HCO₃⁻ กลับเข้าเลือด เมื่อเลือดเป็นเบส ไตขับ HCO₃⁻",
        ("ดูไอออนในปัสสาวะ", "ดูไอออนที่เข้าเลือด", "ตัดสินผลต่อความเป็นกรด"),
        "ค is the intended wrong option; in real kidneys one pump trades potassium for hydrogen ions, so the option is loosely worded."),
    48: (11, "workers-at-a-replication-fork", "เอนไซม์ในการจำลองดีเอ็นเอ", "สารพันธุกรรม",
        "Which statement about DNA replication is wrong.", "",
        "helicase แยกสายดีเอ็นเอ primase สร้าง RNA primer DNA polymerase ต่อที่ปลาย 3′ ของ primer แล้ว ligase เชื่อมชิ้นดีเอ็นเอ",
        ("หาจุดแยกสาย", "หาจุดเริ่มของสายใหม่", "ดูทิศการต่อและรอยต่อ"),
        "Recast on one original drawing; primer removal is left out."),
    49: (11, "from-template-strand-to-peptide", "การถอดรหัสและการแปลรหัส", "การสังเคราะห์โปรตีน",
        "Which statement about a diagram of transcription and translation is right.", "DNA being copied into mRNA, then tRNAs with proline, valine, serine and glycine beside a ribosome.",
        "mRNA มีโคดอน tRNA มีแอนติโคดอน ไรโบโซมสร้างพันธะเพปไทด์และเคลื่อนจากปลาย 5′ ไป 3′ ของ mRNA",
        ("แยกดีเอ็นเอกับอาร์เอ็นเอด้วยเบส", "จับคู่โคดอนกับแอนติโคดอน", "หาไรโบโซม"),
        "Recast on one original drawing; the bases pair correctly throughout."),
    50: (12, "order-of-making-recombinant-dna", "ขั้นตอนการสร้างดีเอ็นเอสายผสม", "เทคโนโลยีทางดีเอ็นเอ",
        "The right order of four steps in making recombinant DNA.", "",
        "ตัดพลาสมิดด้วยเอนไซม์ตัดจำเพาะ เชื่อมด้วย DNA ligase ถ่ายเข้าสู่เซลล์เจ้าบ้าน แล้วคัดเลือกเซลล์ที่ได้ดีเอ็นเอสายผสม",
        ("หาขั้นที่ตัดดีเอ็นเอ", "ดูการเชื่อม", "ดูการเข้าสู่เซลล์และการคัดเลือก"),
        "Recast on four original drawings."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"{'COMPLETE' if done == TOTAL else 'PARTIAL'} {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims" + ("" if done == TOTAL else "; the other questions are pending")
            + ". The text layer is readable; figures and tables are read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2567_q{number:02d}"
        answer = str(import_module(f"otk.sheets.{SHEET}.q{number:02d}").ANSWER)
        paraphrase = f"Question {number}, p{page}: {source}"
        items.append({
            "number": number, "solver": f"q{number:02d}", "title": title, "source": paraphrase,
            "page": page, "figure": figure, "figure_asset": "", "topic": topic, "answer": answer,
            "generator": key, "note": note})
        digest.append({
            "number": number, "stem": paraphrase, "choices": {}, "tag": "", "pages": [page],
            "figure": bool(figure), "answer": answer, "solution": "", "section": ""})
        _write(ROOT / f"otk/knowledge/biology/{slug}.json", {
            "subject": "ชีวะ", "topic": topic, "level": LEVEL,
            "units": [{
                "id": f"biology.{slug.replace('-', '_')}.procedure", "kind": "procedure",
                "title": title, "statement": statement, "steps": list(steps),
                "sources": [{"sheet": SOURCE, "item": number}], "covered_by": [key],
                "note": note}]})
    _write(ROOT / f"otk/sheets/{SHEET}/sheet.json", {
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2567",
        "source_pdf": f"openthaiknowledge-bank/{SOURCE}", "subject": "ชีวะ", "level": LEVEL,
        "note": _state(), "items": items}, indent=1)
    bank = ROOT / "openthaiknowledge-bank"
    if bank.is_dir():
        _write(bank / "_digest" / Path(SOURCE).with_suffix(".json"), {
            "source": SOURCE, "sha256": SHA256, "layout": "numbered",
            "note": _state() + " Paraphrases only; original wording is not reproduced.",
            "items": digest}, indent=1)
        lines = [f"# {Path(SOURCE).stem}", "",
                 f"Source: `openthaiknowledge-bank/{SOURCE}` · {len(digest)} questions · "
                 "paraphrased from the text layer and rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
