"""Idempotently write the POSN 2560 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2560.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-60-biology.pdf"
SHA256 = "b4efd297ef929327"
SHEET = "posn2560_biology"
TOTAL = 130
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "structures-without-membrane", "โครงสร้างที่ไม่มีเยื่อหุ้ม", "โครงสร้างของเซลล์",
        "Which of nucleolus, vacuole, lysosome and nucleus is not surrounded by a lipid bilayer.", "",
        "นิวคลีโอลัส ไรโบโซม และเซนทริโอลไม่มีเยื่อหุ้ม ส่วนไลโซโซม แวคิวโอล และกอลจิมีเยื่อหุ้มชั้นเดียว "
        "นิวเคลียสและไมโทคอนเดรียมีเยื่อหุ้มสองชั้น",
        ("ระบุชื่อโครงสร้างจากรูปร่างและตำแหน่ง", "เลือกโครงสร้างที่เป็น RNA โปรตีน หรือไมโครทิวบูลโดยไม่มีเยื่อหุ้ม"),
        "Generated with an original cell plate; ribosome and centriole added as further cases."),
    2: (2, "plant-only-structures", "โครงสร้างที่พบเฉพาะในเซลล์พืช", "โครงสร้างของเซลล์",
        "Which of ribosome, gap junction, ER and plasmodesmata is in plant but not animal cells.", "",
        "ผนังเซลล์ คลอโรพลาสต์ และพลาสโมเดสมาตาพบในเซลล์พืชแต่ไม่พบในเซลล์สัตว์",
        ("ระบุชื่อโครงสร้างจากภาพ", "ตัดโครงสร้างที่เซลล์ยูแคริโอตทั้งสองแบบมีร่วมกัน"),
        "Generated with an original plate; cell wall and chloroplast added as further cases."),
    4: (2, "meiosis-stage-order", "ลำดับการแบ่งเซลล์แบบไมโอซิส", "การแบ่งเซลล์แบบไมโอซิส",
        "Order four pictures of meiotic stages.",
        "A prophase II, B metaphase I (paired homologues), C early prophase I threads, D metaphase II.",
        "ไมโอซิส I แยกฮอมอโลกัสโครโมโซม แล้วไมโอซิส II แยกซิสเตอร์โครมาทิด ได้สี่เซลล์",
        ("ดูว่าฮอมอโลกัสโครโมโซมยังอยู่ด้วยกันหรือไม่", "ดูจำนวนเซลล์และการแยกของซิสเตอร์โครมาทิด"),
        "Generated panels are original drawings of six stages in a 2n = 4 cell."),
    5: (2, "seeds-per-spore-mother-cell", "จำนวนเซลล์แม่สปอร์กับจำนวนเมล็ด",
        "การสร้างเซลล์สืบพันธุ์ของพืชดอก",
        "How many megaspore mother cells are needed for 320 tomato seeds.", "",
        "megaspore mother cell หนึ่งเซลล์ให้เซลล์ไข่หนึ่งเซลล์ แต่ microspore mother cell หนึ่งเซลล์ให้ละอองเรณูสี่เม็ด",
        ("หนึ่งเมล็ดใช้หนึ่งเซลล์ไข่และหนึ่งละอองเรณู", "หารด้วยจำนวนที่ได้จากเซลล์แม่แต่ละเซลล์"),
        "The generator also asks for microspore mother cells."),
    7: (3, "proton-flow-atp-synthase", "ทิศทางของโปรตอนผ่าน ATP synthase", "การสร้าง ATP",
        "Choose the correct rows of a table comparing ATP production in mitochondria and chloroplasts.",
        "Table: A energy source, B site of proton build-up, C protein protons cross, D time of day.",
        "โปรตอนสะสมในช่องระหว่างเยื่อหุ้มของไมโทคอนเดรียและในลูเมนของไทลาคอยด์ แล้วไหลผ่าน ATP synthase สู่เมทริกซ์และสโตรมา",
        ("หาด้านของเยื่อที่โซ่ถ่ายทอดอิเล็กตรอนปั๊มโปรตอนไป", "ให้โปรตอนไหลกลับตามความต่างของความเข้มข้น"),
        "Only row C is right. Recast as reading the proton path from an original plate."),
    12: (4, "oligosaccharide-formula", "สูตรเคมีของโอลิโกแซ็กคาไรด์", "คาร์โบไฮเดรต",
         "Molecular formula of a six-hexose chain of Glu and Gal.", "",
         "โอลิโกแซ็กคาไรด์สายตรงที่มีเฮกโซส n หน่วยมีสูตร (C₆H₁₂O₆)n ลบน้ำ n − 1 โมเลกุล",
         ("นับจำนวนหน่วยย่อยและพันธะไกลโคซิดิก", "หักน้ำหนึ่งโมเลกุลต่อหนึ่งพันธะ"), ""),
    15: (5, "osmosis-bag-mass-graph", "ออสโมซิสของถุงเซลโลเฟน", "การลำเลียงสารผ่านเยื่อ",
         "Judge three statements about a sucrose bag whose mass rises in a sucrose solution.",
         "Graph: bag mass rises quickly, then levels off.",
         "ถ้ามวลถุงเพิ่ม สารละลายนอกถุงเป็นไฮโพโทนิกและน้ำเข้าถุง ถ้ามวลลด สารละลายนอกถุงเป็นไฮเพอร์โทนิก",
         ("ตรวจว่าตัวละลายผ่านถุงได้หรือไม่", "อ่านทิศการเปลี่ยนมวลจากกราฟแล้วเทียบความเข้มข้น"),
         "The falling-mass case and numerical concentrations are added."),
    16: (5, "hen-feathering-sex-limited", "ลักษณะขนหางไก่ที่จำกัดเพศ", "ลักษณะที่ขึ้นกับเพศ",
         "Fill in two phenotypes in a table of hen feathering by genotype and sex.",
         "Table: Hh male is A, hh female is B.",
         "ขนหางยาวแสดงออกเฉพาะไก่ตัวผู้จีโนไทป์ hh ตัวเมียทุกจีโนไทป์มีขนหางสั้น",
         ("ดูเพศของไก่ก่อน", "ถ้าเป็นตัวผู้จึงดูว่ามีแอลลีล H หรือไม่"), ""),
    17: (6, "linkage-test-cross-distance", "ยีนลิงค์และระยะทางบนโครโมโซม", "ยีนบนโครโมโซมเดียวกัน",
         "Interpret 40:10:10:40 offspring for two fin genes in fish.", "",
         "ลูกกลุ่มใหญ่สองกลุ่มบอกการเรียงแอลลีลเดิม และร้อยละของลูกกลุ่มเล็กรวมกันคือระยะทางเป็น cM",
         ("แยกลูกแบบพ่อแม่กับลูกที่เกิดจากการแลกเปลี่ยน", "หารจำนวนลูกที่เกิดจากการแลกเปลี่ยนด้วยลูกทั้งหมด"),
         "The paper's cross (long red x long red) cannot give these counts; the generator uses a test cross."),
    20: (6, "baldness-haemophilia-probability", "โอกาสเกิดหัวล้านร่วมกับฮีโมฟีเลีย", "ลักษณะที่ขึ้นกับเพศ",
         "Probability of a bald son with haemophilia from a doubly heterozygous mother.", "",
         "ลักษณะหัวล้านเป็นลักษณะเด่นในเพศชายและด้อยในเพศหญิง ฮีโมฟีเลียเป็นลักษณะด้อยบนโครโมโซม X จึงคูณโอกาสของแต่ละส่วนได้",
         ("หาโอกาสของเพศและของลักษณะหัวล้านตามเพศนั้น", "คูณด้วยโอกาสได้แอลลีลบนโครโมโซม X จากแม่"), ""),
    3: (2, "cell-junction-jobs", "รอยต่อระหว่างเซลล์กับหน้าที่", "โครงสร้างของเซลล์",
        "Which statement on nucleosome size, prokaryotic flagella, fungal walls or gap junctions is right.", "",
        "gap junction เป็นช่องให้ไอออนผ่านระหว่างเซลล์ tight junction ปิดช่องว่าง desmosome ยึดเซลล์กับเซลล์ "
        "และ hemidesmosome ยึดเซลล์กับ basement membrane",
        ("ดูว่ารอยต่อเป็นช่องเปิด ปิดสนิท หรือมีเส้นใยยึด", "จับคู่รูปร่างกับหน้าที่"),
        "Recast around the right option, gap junctions; the three false statements are explained in the solver."),
    6: (2, "electron-carrier-forms", "ตัวรับและตัวให้อิเล็กตรอน", "การหายใจระดับเซลล์",
        "Which coenzyme accepts electrons from glucose and carries them to electron transport.", "",
        "NAD⁺ รับอิเล็กตรอนจากการสลายสารอาหารเป็น NADH ส่วน NADP⁺ รับอิเล็กตรอนจากปฏิกิริยาแสงเป็น NADPH",
        ("ระบุว่าเป็นการหายใจหรือการสังเคราะห์ด้วยแสง", "ดูว่าโคเอนไซม์รับหรือให้อิเล็กตรอน"),
        "Photosynthesis and electron-giving reactions are added so all four forms can be right."),
    8: (3, "food-entry-into-respiration", "จุดที่สารอาหารเข้าสู่การหายใจระดับเซลล์", "การหายใจระดับเซลล์",
        "Which stage of respiration the products of fatty acid breakdown enter.", "",
        "กรดไขมันเข้าเป็น acetyl CoA กลีเซอรอลเข้าที่ G3P และกรดอะมิโนเข้าเป็นกรดคีโต เช่น pyruvate หรือกรดในวัฏจักรเครบส์",
        ("หาสารที่ได้หลังสลายหรือตัดหมู่อะมิโน", "เทียบจำนวนคาร์บอนกับสารในวิถี"),
        "Generated on an original pathway map; glycerol and four amino acids added."),
    9: (3, "pyruvate-oxidation-products", "ผลิตภัณฑ์จากการเปลี่ยน pyruvate เป็น acetyl CoA", "การหายใจระดับเซลล์",
        "Find the false statement about oxidative decarboxylation of pyruvate.", "",
        "pyruvate หนึ่งโมเลกุลให้ acetyl CoA, NADH และ CO₂ อย่างละหนึ่งโมเลกุล โดยไม่สร้าง FADH₂",
        ("หาจำนวน pyruvate", "คูณผลิตภัณฑ์ต่อหนึ่ง pyruvate"), "Recast as counting the products."),
    10: (3, "beta-oxidation-counts", "การสลายกรดไขมันด้วย beta oxidation", "การหายใจระดับเซลล์",
         "Find the false statement about breaking down sugars, glycerol, fatty acids and amino acids.", "",
         "beta oxidation ตัดกรดไขมันครั้งละ 2 คาร์บอน กรดไขมัน 2n คาร์บอนให้ acetyl CoA n โมเลกุลใน n − 1 รอบ",
         ("หารจำนวนคาร์บอนด้วยสอง", "ลบหนึ่งเพื่อหาจำนวนรอบ"),
         "The false option cuts one carbon at a time; the generator makes that the main slip."),
    11: (4, "cellulose-and-chitin", "โครงสร้างของเซลลูโลสและไคทิน", "คาร์โบไฮเดรต",
         "Which rows of a table comparing cellulose and chitin are right.",
         "Table: 1 found in algal / fungal walls, 2 branched / straight, 3 both made of glucose.",
         "เซลลูโลสและไคทินเป็นสายตรง เซลลูโลสมีหน่วยย่อยเป็นกลูโคส ไคทินมีหน่วยย่อยเป็น N-acetylglucosamine",
         ("ตัดสายที่ขดหรือแตกแขนงออก", "ดูว่าหน่วยย่อยมีหมู่ที่มีไนโตรเจนหรือไม่"),
         "Only row 1 is right. Generated with original chain drawings."),
    13: (4, "sex-steroid-groups", "โครงสร้างของฮอร์โมนเพศ", "ลิพิด",
         "How the molecules of oestrogen and testosterone differ.", "",
         "estradiol และ testosterone มีวงแหวนสี่วงเหมือนกัน ต่างกันที่หมู่ฟังก์ชัน โดย estradiol มีวงอะโรมาติกที่มีหมู่ OH "
         "และ testosterone มีหมู่คีโตน",
         ("ดูหมู่ฟังก์ชันที่วงแรก", "ดูหมู่ที่ต่อกับวงห้าเหลี่ยม"),
         "Generated with structural formulas whose atoms are counted against the real formulas."),
    14: (4, "membrane-transport-pictures", "การลำเลียงสารแบบต่าง ๆ ผ่านเยื่อหุ้มเซลล์", "การลำเลียงสารผ่านเยื่อ",
         "Which animal-cell process resembles the release of pectin in cell plate formation.", "",
         "exocytosis ปล่อยสารออกโดยเวสิเคิลรวมกับเยื่อ pinocytosis นำของเหลวเข้า phagocytosis โอบล้อมชิ้นใหญ่ "
         "และ active transport ใช้โปรตีนกับ ATP",
         ("ดูทิศทางของสาร", "ดูว่าใช้เวสิเคิลหรือโปรตีน"), "Six further events added."),
    18: (6, "inheritance-pattern-from-families", "แบบแผนการถ่ายทอดลักษณะผิดปกติ", "การถ่ายทอดลักษณะบนโครโมโซมเพศ",
         "Name the inheritance pattern from a description of who is affected.", "",
         "ถ้าผลของลูกชายและลูกสาวต่างกัน ยีนอยู่บนโครโมโซม X ถ้าแอลลีลเดียวทำให้ผิดปกติ แอลลีลนั้นเป็นแอลลีลเด่น",
         ("เทียบลูกชายกับลูกสาวของพ่อที่ผิดปกติและของแม่ที่ผิดปกติ", "ดูว่าลูกที่ได้แอลลีลเดียวแสดงอาการหรือไม่"),
         "Generated from pooled pedigrees so each of the four patterns can be right."),
    19: (6, "polygenic-f2-extremes", "การถ่ายทอดลักษณะแบบพอลิยีน", "พอลิยีน",
         "Judge three statements about polygenic inheritance.", "",
         "ยีนแบบสะสม n คู่ให้ฟีโนไทป์ 2n + 1 แบบใน F2 และลักษณะสุดขั้วแต่ละแบบมีสัดส่วน 1/4ⁿ",
         ("นับจำนวนฟีโนไทป์แล้วหาจำนวนคู่ยีน", "คูณสัดส่วนของลักษณะสุดขั้วกับจำนวนลูก"),
         "All three statements are right; recast as reading an F2 bar chart."),
    21: (7, "gastric-gland-cells", "เซลล์ในต่อมของกระเพาะอาหาร", "ระบบย่อยอาหาร",
         "What steroid drugs do to acid, mucus and the wall of the stomach.", "",
         "เซลล์เมือกปกป้องผนังกระเพาะ parietal cell สร้างกรดและ intrinsic factor chief cell สร้าง pepsinogen และ G cell สร้าง gastrin",
         ("หาสารที่เกี่ยวข้องกับยาหรืออาการ", "จับคู่สารกับเซลล์ที่หลั่ง"),
         "Mucus falls and the wall is wounded (2, 3). Recast on an original plate of a gastric gland."),
    22: (7, "intracellular-digestion", "การย่อยภายในเซลล์และภายนอกเซลล์", "ระบบย่อยอาหาร",
         "Which of four events is intracellular digestion.", "",
         "การย่อยภายในเซลล์เกิดในเวสิเคิลที่รวมกับไลโซโซม ส่วนการย่อยภายนอกเซลล์เกิดเมื่อเอนไซม์ถูกปล่อยออกหรืออยู่ที่ผิวเซลล์",
         ("หาบริเวณที่เอนไซม์พบกับสิ่งที่ถูกย่อย", "ดูว่าบริเวณนั้นอยู่ในเซลล์หรือไม่"),
         "The paper calls the disaccharide enzyme enterokinase, which in fact activates trypsinogen; the generator avoids it."),
    23: (7, "pressure-and-speed-in-vessels", "ความดันและความเร็วของเลือดในหลอดเลือด", "ระบบหมุนเวียนเลือด",
         "Compare blood pressure and speed between artery, arteriole, venule and vein.", "",
         "ความดันเลือดลดลงตลอดทางจาก artery ถึง vein ส่วนความเร็วต่ำสุดใน capillary เพราะพื้นที่หน้าตัดรวมมากที่สุด",
         ("เส้นที่ลดลงตลอดคือความดัน", "ความเร็วแปรผกผันกับพื้นที่หน้าตัดรวม"), "Recast as reading an original graph."),
    24: (7, "respiratory-pigments", "สารสีที่ใช้ลำเลียงออกซิเจนในเลือดสัตว์", "ระบบหมุนเวียนเลือด",
         "Which animal has no respiratory pigment in its blood.", "",
         "แมลงไม่มีสารสีลำเลียงออกซิเจน ครัสเตเชียนและหมึกมี hemocyanin สัตว์มีกระดูกสันหลังและไส้เดือนดินมี hemoglobin",
         ("ระบุกลุ่มของสัตว์", "จับคู่กลุ่มกับสารสี"), "Six further animals and two further questions added."),
    25: (7, "carbon-dioxide-transport", "การลำเลียงคาร์บอนไดออกไซด์ในเลือด", "การแลกเปลี่ยนแก๊ส",
         "Which body fluids, cells and proteins take part in carrying carbon dioxide.", "",
         "CO₂ ราวร้อยละ 70 ลำเลียงในรูป HCO₃⁻ ร้อยละ 23 จับกับ hemoglobin และร้อยละ 7 ละลายในพลาสมา",
         ("แยกรูปที่ละลาย รูปที่จับโปรตีน และรูปไอออน", "เทียบสัดส่วนของแต่ละรูป"),
         "Recast on an original plate of a capillary."),
    26: (7, "leaking-heart-valves", "ผลของลิ้นหัวใจรั่ว", "ระบบหมุนเวียนเลือด",
         "What happens to blood pressure when the bicuspid valve leaks.", "",
         "ลิ้น bicuspid รั่วทำให้เลือดย้อนเข้าห้องบนซ้ายและ systolic pressure ลดลง ลิ้น aortic รั่วทำให้ diastolic pressure ลดลง",
         ("ดูว่าเลือดย้อนขณะห้องล่างบีบหรือคลายตัว", "ดูว่าผลเกิดที่หัวใจซีกใด"),
         "Three further valves added on an original plate."),
    27: (8, "plasma-volume", "ปริมาตรพลาสมาในร่างกาย", "ระบบหมุนเวียนเลือด",
         "About how much plasma a 50 kg person has.", "",
         "เลือดมีประมาณร้อยละ 8 ของมวลร่างกาย และพลาสมาเป็นส่วนที่เหลือจากเม็ดเลือดแดงหลังปั่นแยก",
         ("คูณมวลร่างกายด้วยร้อยละ 8", "คูณด้วยสัดส่วนของชั้นที่ถาม"),
         "The red cell share is read from an original drawing of spun blood."),
    28: (8, "blood-clotting-steps", "กลไกการแข็งตัวของเลือด", "ระบบหมุนเวียนเลือด",
         "What is needed to turn fibrinogen into fibrin.", "",
         "prothrombin เปลี่ยนเป็น thrombin แล้ว thrombin เปลี่ยน fibrinogen ที่ละลายน้ำเป็นเส้นใย fibrin",
         ("หาเอนไซม์ของปฏิกิริยาสุดท้าย", "ไล่ย้อนหาสารตั้งต้นของเอนไซม์"), ""),
    29: (8, "liver-and-blood-glucose", "ตับกับการรักษาระดับน้ำตาลในเลือด", "การรักษาดุลยภาพ",
         "How the liver helps to keep the blood sugar level.", "",
         "เมื่อน้ำตาลสูง insulin ทำให้ตับเก็บกลูโคสเป็นไกลโคเจน เมื่อน้ำตาลต่ำ glucagon ทำให้ตับสลายไกลโคเจนเป็นกลูโคส",
         ("ดูว่าระดับน้ำตาลสูงหรือต่ำกว่าปกติ", "เลือกฮอร์โมนและปฏิกิริยาที่ทำให้กลับสู่ปกติ"), ""),
    30: (8, "drug-route-in-the-blood", "เส้นทางของยาในระบบหมุนเวียนเลือด", "ระบบหมุนเวียนเลือด",
         "The shortest way a swallowed headache drug takes to the brain.", "",
         "เลือดจากลำไส้เล็กผ่านตับ หัวใจ ปอด แล้วกลับเข้าหัวใจก่อนไปเลี้ยงสมอง",
         ("หาว่าเลือดจากจุดที่ดูดซึมไปที่ใดต่อ", "ผ่านปอดก่อนออกจากหัวใจซีกซ้าย"),
         "Injection, inhalation and other target organs added, with an original map."),
    31: (8, "plant-movements", "การเคลื่อนไหวของพืชต่อสิ่งเร้า", "การตอบสนองของพืช",
         "Which statement about directional and non-directional plant movements is wrong.", "",
         "การเจริญเข้าหาหรือหนีสิ่งเร้ามีทิศทางตามสิ่งเร้า ส่วนการหุบของไมยราบเกิดจากแรงดันเต่งที่พัลไวนัสและไม่มีทิศทางตามสิ่งเร้า",
         ("ระบุสิ่งเร้า", "ดูว่าทิศการเคลื่อนไหวขึ้นกับทิศสิ่งเร้าหรือไม่"), "Recast on four original panels."),
    32: (8, "plant-hormone-routes", "แหล่งสร้างและการลำเลียงฮอร์โมนพืช", "การตอบสนองของพืช",
         "Where IAA, ethylene, gibberellin and zeatin are made and how they travel.", "",
         "auxin ลำเลียงจากปลายยอดลงสู่ราก cytokinin จากปลายรากขึ้นทางไซเลม ethylene แพร่เป็นแก๊ส และ abscisic acid ทำให้ปากใบปิด",
         ("นึกถึงแหล่งสร้างของฮอร์โมน", "จับคู่กับจุดเริ่มต้นของลูกศร"),
         "Zeatin does come from the root tips but rises in xylem, not phloem."),
    33: (9, "stomata-opening", "กลไกการเปิดปิดปากใบ", "การคายน้ำของพืช",
         "Which statement about stomata is right.", "",
         "ปากใบเปิดเมื่อ K⁺ เข้าสู่เซลล์คุมแล้วน้ำออสโมซิสตามเข้าไปจนเซลล์เต่ง และปิดเมื่อเกิดในทิศตรงข้าม",
         ("ดูว่าปากใบกว้างขึ้นหรือแคบลง", "น้ำเคลื่อนตาม K⁺"), "Recast on an original before-and-after plate."),
    34: (9, "plant-hormone-effects", "หน้าที่ของฮอร์โมนพืช", "การตอบสนองของพืช",
         "Which hormone is matched to its right effect.", "",
         "auxin กระตุ้นการออกรากและข่มตาข้าง cytokinin กระตุ้นตาข้าง gibberellin ยืดลำต้น ethylene เร่งผลสุก abscisic acid ยับยั้งการงอก",
         ("แยกว่ากระตุ้นหรือยับยั้ง", "จับคู่ผลกับฮอร์โมน"), "Ten effects over five hormones."),
    35: (9, "flowering-plant-life-cycle", "วัฏจักรชีวิตของพืชดอก", "การสืบพันธุ์ของพืชดอก",
         "Which statement about meiosis, mitosis and gametophytes in flowering plants is right.", "",
         "สปอโรไฟต์สร้างสปอร์ด้วย meiosis สปอร์เจริญเป็นแกมีโทไฟต์ด้วย mitosis และแกมีโทไฟต์สร้างเซลล์สืบพันธุ์ด้วย mitosis",
         ("กำกับจำนวนชุดโครโมโซมทุกระยะ", "หาขั้นที่ลดหรือเพิ่มชุดโครโมโซม"),
         "Two printed options hold: meiosis before fertilisation, and gametes made by mitosis. The first is recorded."),
    36: (9, "wood-and-bark-layers", "เนื้อไม้และเปลือกไม้", "โครงสร้างและการเจริญเติบโตของพืช",
         "Which statement about heartwood, hard wood, bark and stem growth is right.", "",
         "เปลือกไม้คือเนื้อเยื่อด้านนอก vascular cambium ทั้งหมด กระพี้ลำเลียงน้ำ ส่วนแก่นไม้ไม่ลำเลียงน้ำแล้ว",
         ("หาชั้น vascular cambium", "แยกเนื้อไม้ใหม่กับเนื้อไม้เก่า"),
         "Bark is not from the cork cambium alone. Recast on an original plate of a cut log."),
    37: (9, "root-and-stem-sections", "ภาพตัดขวางรากและลำต้น", "โครงสร้างและการเจริญเติบโตของพืช",
         "Which statement comparing monocot and dicot structure is right.", "",
         "รากมีไซเลมสลับกับโฟลเอ็ม ลำต้นมีไซเลมและโฟลเอ็มรวมเป็นกลุ่ม รากพืชใบเลี้ยงเดี่ยวมีไซเลมหลายแฉกกว่าใบเลี้ยงคู่",
         ("แยกรากกับลำต้นจากการเรียงไซเลมและโฟลเอ็ม", "แยกพืชใบเลี้ยงเดี่ยวกับคู่จากแบบแผน"),
         "Bundle sheaths in some leaves is the right option. Recast on four original sections."),
    38: (10, "embryo-sac-parts", "ส่วนประกอบของถุงเอ็มบริโอ", "การสืบพันธุ์ของพืชดอก",
         "Three statements: ploidy of three cells, parts of a perfect flower, contents of an embryo sac.", "",
         "ถุงเอ็มบริโอมี antipodal 3 เซลล์ polar nuclei 2 นิวเคลียส synergid 2 เซลล์ และเซลล์ไข่ 1 เซลล์",
         ("หาด้านไมโครไพล์จากหลอดเรณู", "แยกเซลล์ไข่ออกจาก synergid"), "Only statement 3 holds."),
    39: (10, "from-ovary-to-fruit", "การเปลี่ยนแปลงหลังการปฏิสนธิ", "การสืบพันธุ์ของพืชดอก",
         "What the ovary wall and the ovule wall become after fertilisation.", "",
         "ผนังรังไข่เจริญเป็นผนังผล ผนังออวุลเจริญเป็นเปลือกเมล็ด polar nuclei ที่รวมกับสเปิร์มเป็นเอนโดสเปิร์ม และไซโกตเป็นเอ็มบริโอ",
         ("เรียงชั้นจากนอกเข้าใน", "จับคู่ชั้นก่อนและหลังการปฏิสนธิ"), ""),
    40: (10, "fruit-types-and-seed-stores", "ชนิดของผลและแหล่งสะสมอาหารในเมล็ด", "การสืบพันธุ์ของพืชดอก",
         "Which statement about fruit types and seed food stores is right.", "",
         "ผลเดี่ยวเกิดจากรังไข่เดียว ผลกลุ่มจากหลายรังไข่ในดอกเดียว ผลรวมจากหลายดอก เมล็ดถั่วสะสมอาหารในใบเลี้ยง เมล็ดธัญพืชและละหุ่งในเอนโดสเปิร์ม",
         ("นับดอกและรังไข่", "ดูว่าเมล็ดมีใบเลี้ยงหนาหรือเอนโดสเปิร์ม"), "Seventeen Thai fruits and seeds."),
    41: (10, "action-potential-channels", "ช่องไอออนขณะเกิดแอกชันโพเทนเชียล", "ระบบประสาท",
         "Which channels and pump are open at the peak of an action potential.", "",
         "Na⁺ channel เปิดทำให้ความต่างศักย์พุ่งขึ้น จากนั้น Na⁺ channel ปิดและ K⁺ channel เปิดทำให้ความต่างศักย์ลดลงจนต่ำกว่าระยะพัก",
         ("ดูว่ากราฟกำลังขึ้นหรือลง", "จับคู่กับไอออนที่เคลื่อนที่"),
         "The recorded option (no printed key) has the sodium-potassium pump shut, though it never stops. Recast on a graph."),
    42: (10, "synapse-potentials", "ผลของสารสื่อประสาทต่อเซลล์หลังไซแนปส์", "ระบบประสาท",
         "What a transmitter does to the potential of a dendrite.", "",
         "สารสื่อประสาทอาจทำให้เกิด depolarization หรือ hyperpolarization ขึ้นกับไอออนที่ผ่านโปรตีนตัวรับ",
         ("ดูประจุและทิศทางของไอออน", "เทียบกับความต่างศักย์ระยะพัก"), "Either change is possible."),
    43: (10, "embryo-brain-vesicles", "การเจริญของสมองในเอ็มบริโอ", "ระบบประสาท",
         "Which adult structure a faulty embryonic hindbrain would affect.", "",
         "สมองส่วนหน้าเจริญเป็น cerebrum thalamus hypothalamus สมองส่วนหลังเจริญเป็น cerebellum pons medulla oblongata",
         ("ระบุสามส่วนของหลอดประสาท", "จับคู่กับโครงสร้างที่โตเต็มวัย"), "Recast on an original plate of an embryo."),
    44: (11, "invertebrate-nervous-systems", "ระบบประสาทของสัตว์ไม่มีกระดูกสันหลัง", "ระบบประสาท",
         "Which feature of its nervous system lets a cuttlefish react fast.", "",
         "ไฮดรามีร่างแหประสาท ดาวทะเลมีวงแหวนประสาท พลานาเรียมีแบบขั้นบันได หมึกมีสมองและปมประสาทขนาดใหญ่",
         ("ดูว่ามีศูนย์รวมที่ส่วนหัวหรือไม่", "ดูแบบแผนของเส้นประสาท"), "Recast on four original panels."),
    45: (11, "human-brain-parts", "หน้าที่ของสมองส่วนต่าง ๆ", "ระบบประสาท",
         "Which part of the brain helps to control movement.", "",
         "cerebellum ประสานการเคลื่อนไหวและการทรงตัว cerebrum เริ่มสั่งการ medulla คุมการหายใจ hypothalamus คุมอุณหภูมิ",
         ("ระบุชื่อส่วนจากภาพ", "จับคู่กับหน้าที่"),
         "Cerebellum is intended, though the cerebrum starts voluntary movement."),
    46: (11, "vertebrate-brain-trend", "แนวโน้มวิวัฒนาการของสมอง", "ระบบประสาท",
         "Which is not a trend in the evolution of animal brains.", "",
         "จากปลาถึงสัตว์เลี้ยงลูกด้วยนม สัดส่วนของสมองส่วนหน้าเพิ่มขึ้น ไม่ใช่สมองส่วนหลัง",
         ("เทียบสัดส่วน cerebrum ในแต่ละภาพ", "เรียงจากน้อยไปมาก"),
         "The plate's areas are drawn from rounded illustrative shares, not measurements."),
    47: (11, "semicircular-canal-spin", "การรับรู้การหมุนในหูชั้นใน", "อวัยวะรับความรู้สึก",
         "Why a student staggers after spinning round.", "",
         "ของเหลวใน semicircular canal มีความเฉื่อย เมื่อหยุดหมุนจึงยังไหลต่อและกระตุ้นเซลล์ขน",
         ("เทียบอัตราเร็วของผนังท่อกับของเหลว", "หาช่วงที่ต่างกัน"), "The check simulates the fluid's drag."),
    48: (11, "cochlea-frequency-map", "ตำแหน่งรับเสียงสูงต่ำใน cochlea", "อวัยวะรับความรู้สึก",
         "Which animal, stimulus and receptor are matched.", "",
         "เสียงความถี่สูงทำให้เยื่อส่วนต้นของ cochlea สั่นแรงที่สุด เสียงความถี่ต่ำทำให้ส่วนปลายสั่นแรงที่สุด",
         ("หาส่วนต้นจากกระดูกโกลน", "เรียงความถี่จากสูงไปต่ำตามท่อ"), "The check uses Greenwood's frequency map."),
    49: (12, "contact-lens-focus", "การแก้สายตาด้วยคอนแทกต์เลนส์", "อวัยวะรับความรู้สึก",
         "Where a contact lens for short sight makes the light fall.", "",
         "สายตาสั้นโฟกัสหน้าเรตินา เลนส์เว้าเลื่อนโฟกัสไปด้านหลัง สายตายาวโฟกัสหลังเรตินา เลนส์นูนเลื่อนมาด้านหน้า",
         ("หาตำแหน่งโฟกัสเทียบกับเรตินา", "เลือกเลนส์ที่เลื่อนโฟกัสไปยังเรตินา"),
         "Retina is recorded; the fovea, another option, is part of it."),
    50: (12, "ear-parts", "ส่วนประกอบของหูและหน้าที่", "อวัยวะรับความรู้สึก",
         "Which part of the ear strengthens the vibration.", "",
         "เยื่อแก้วหูรับคลื่นเสียง กระดูกหูเพิ่มแรงสั่น cochlea สร้างกระแสประสาท semicircular canals รับรู้การหมุน",
         ("ไล่เส้นทางเสียงจากนอกเข้าใน", "แยกส่วนที่ใช้ทรงตัว"),
         "Two options, incus and stapes, are both ear bones; stapes is recorded."),
}


def _write(path, data, indent=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=indent) + "\n", encoding="utf-8")


def _state():
    done = len(ITEMS)
    return (f"PARTIAL {done}/{TOTAL}: questions {', '.join(map(str, sorted(ITEMS)))} have independent "
            "solvers, generators and knowledge claims; the other questions are pending. The text "
            "layer's Thai is garbled, so items are read from rendered pages.")


def main():
    items, digest = [], []
    for number, (page, slug, title, topic, source, figure, statement, steps, note) in sorted(ITEMS.items()):
        key = f"biology.posn2560_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2560",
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
                 "paraphrased from rendered pages", ""]
        for item in digest:
            lines += [f"## {item['number']}", ""]
            if item["figure"]:
                lines += [f"*(figure on p.{item['pages'][0]})*", ""]
            lines += [item["stem"], "", f"**ตอบ** {item['answer']}", ""]
        target = bank / "_digest" / Path(SOURCE).with_suffix(".md")
        target.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
