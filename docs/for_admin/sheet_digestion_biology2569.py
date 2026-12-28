"""Idempotently write the POSN 2569 biology sheet record, knowledge units and digest.

Run from anywhere: ``python docs/for_admin/sheet_digestion_biology2569.py``. Add a
wave by adding rows to ITEMS once their solvers and generators exist. The private
digest is written only where the maintainers' bank is present.
"""

import json
from importlib import import_module
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = "biology/level/upper-secondary/posn-biology/posn1-69-biology.pdf"
SHA256 = "766cd645ee294175"
SHEET = "posn2569_biology"
TOTAL = 120
LEVEL = "โอลิมปิก (สอวน.)"

# number: (page, slug, title, topic, source paraphrase, figure reading, statement, steps, note)
ITEMS = {
    1: (2, "glucose-storage-osmosis", "การสะสมกลูโคสกับสมดุลน้ำ", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Why a cell stores polysaccharide rather than much free glucose.", "",
        "แรงดันออสโมติกขึ้นกับจำนวนอนุภาคของตัวละลาย การรวมกลูโคสเป็นพอลิแซ็กคาไรด์จึงรบกวนสมดุลน้ำน้อยกว่า",
        ("นับจำนวนโมเลกุลที่ละลาย ไม่ใช่จำนวนหน่วยกลูโคส", "เซลล์ที่มีอนุภาคมากกว่าดึงน้ำเข้ามากกว่า"),
        "Recast on four cells holding the same 48 glucose units."),
    2: (2, "membrane-fluidity", "กรดไขมันกับความเหลวของเยื่อหุ้มเซลล์", "เยื่อหุ้มเซลล์",
        "Fatty acids expected in membranes of bacteria living at 70 °C and at -2 °C.",
        "Table of five fatty acids: carbons, double bonds and melting point.",
        "พันธะคู่ทำให้สายกรดไขมันงอ เรียงชิดกันไม่ได้ จุดหลอมเหลวจึงต่ำ สิ่งมีชีวิตในที่เย็นมีกรดไขมันไม่อิ่มตัวมากกว่า",
        ("นับพันธะคู่ในหางกรดไขมัน", "ที่ร้อนใช้จุดหลอมเหลวสูง ที่เย็นใช้จุดหลอมเหลวต่ำ"),
        "Recast on four drawn membranes; melting points are the paper's."),
    3: (2, "ribonuclease-folding", "การคลายตัวและพับตัวของ ribonuclease", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which statement about urea and beta-mercaptoethanol acting on ribonuclease A is wrong.",
        "Native, denatured and randomly cross-linked ribonuclease, joined by arrows.",
        "urea ทำลายพันธะไฮโดรเจนและแรงที่ช่วยพับ β-mercaptoethanol รีดิวซ์พันธะไดซัลไฟด์ ลำดับกรดแอมิโนกำหนดรูปร่างสามมิติ",
        ("ดูว่ามีสารใดอยู่ขณะที่พันธะไดซัลไฟด์เกิด", "ถ้ายังมี urea พันธะจะจับคู่แบบสุ่ม"),
        "Recast on four original drawings; disulfide bonds hold tertiary, not secondary, structure."),
    4: (3, "straw-cellulose", "พอลิแซ็กคาไรด์กับเอนไซม์ที่ย่อย", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Which polysaccharide to test the enzymes of Trichoderma reesei on, for bioethanol from rice straw.",
        "Table of monomer, bond and form for four polysaccharides.",
        "ฟางข้าวมีเซลลูโลสเป็นส่วนใหญ่ เซลลูโลสเป็นสายตรงของกลูโคสที่ต่อกันด้วยพันธะ β-1,4 และไม่ละลายน้ำ",
        ("หาชนิดของน้ำตาลและพันธะในสายหลัก", "ดูว่ามีกิ่งหรือไม่"),
        "Generated with original chains, bonds labelled."),
    5: (3, "one-amino-acid-change", "ผลของการเปลี่ยนกรดแอมิโนหนึ่งหน่วย", "สารอินทรีย์ในสิ่งมีชีวิต",
        "Why changing one amino acid can affect the work of a whole protein.", "",
        "ลำดับกรดแอมิโนกำหนดการพับตัว การเปลี่ยนที่กระทบรูปร่างของช่องจับทำให้โปรตีนเสียหน้าที่ แต่บางตำแหน่งไม่มีผล",
        ("เทียบลำดับว่าต่างกันกี่หน่วย", "ดูว่าสารตั้งต้นยังเข้าช่องได้หรือไม่"),
        "Recast on four original mutants."),
    6: (3, "objective-and-brightness", "กำลังขยายกับความสว่างของภาพ", "กล้องจุลทรรศน์",
        "What is true when a light microscope is switched to a stronger objective.", "",
        "เลนส์กำลังขยายสูงให้ภาพใหญ่ขึ้น พื้นที่ที่เห็นแคบลง และภาพมืดลง จึงต้องเปิดไดอะแฟรมให้กว้างขึ้น",
        ("ดูการเปลี่ยนขนาดของเซลล์", "ดูการเปลี่ยนความสว่าง"),
        "Recast on original views beside a 10x view; the brightness steps are illustrative."),
    7: (3, "micrometer-calibration", "การวัดขนาดเซลล์ด้วยไมโครมิเตอร์", "กล้องจุลทรรศน์",
        "Length of a cell 30 ocular divisions long, from the matched scales.",
        "20 small stage divisions of 0.005 mm (numbered 0-100) lie over 40 ocular divisions.",
        "ความยาวจริงของ 1 ช่อง ocular = (จำนวนช่อง stage × ค่าต่อช่อง) ÷ จำนวนช่อง ocular ที่ตรงกัน",
        ("หาค่าของ 1 ช่อง ocular จากช่วงที่ตรงกัน", "คูณด้วยจำนวนช่องที่วัดได้"),
        "The paper numbers the stage scale 0-100 but draws 20 small divisions; the generator numbers the divisions."),
    8: (3, "choosing-a-microscope", "การเลือกใช้กล้องจุลทรรศน์", "กล้องจุลทรรศน์",
        "Microscopes for a live paramecium, a whole small insect and the surface of pollen.", "",
        "กล้องเชิงประกอบใช้แสงผ่านตัวอย่างบาง สเตอริโอดูวัตถุทั้งชิ้น SEM ดูพื้นผิวสามมิติ TEM ดูโครงสร้างภายในเซลล์",
        ("ดูว่าภาพเป็นสีจริงหรือขาวดำ", "ดูว่าเห็นพื้นผิวหรือเห็นภายใน"),
        "Recast on four original images; TEM added."),
    9: (4, "cytoskeleton-jobs", "หน้าที่ของไซโทสเกเลตัน", "โครงสร้างของเซลล์",
        "Which cytoskeletal protein colchicine acts on, and what it stops.", "",
        "microtubule สร้างจาก tubulin ใช้แยกโครโมโซม microfilament สร้างจาก actin ใช้คอดเซลล์และค้ำไมโครวิลไล "
        "keratin เป็น intermediate filament ที่ช่วยยึดเซลล์",
        ("ระบุโครงสร้างในภาพ", "จับคู่กับโปรตีนที่เป็นส่วนประกอบ"),
        "Recast on four original cells."),
    10: (4, "egg-cell-at-ovulation", "ระยะของเซลล์ไข่มนุษย์", "การแบ่งเซลล์แบบไมโอซิส",
        "Which statement about the human cell that enters the oviduct from the ovary is wrong.", "",
        "เซลล์ที่ตกไข่คือ secondary oocyte ที่หยุดในเมทาเฟส II มีโครโมโซมชุดเดียว แต่ละแท่งมีสองโครมาทิด",
        ("นับ polar body", "ดูว่าฮอมอโลกัสโครโมโซมยังเข้าคู่กันหรือไม่"),
        "Recast on four original stages; human egg spindles are drawn without centrioles."),
    11: (4, "route-of-a-new-protein", "เส้นทางของโปรตีนที่สร้างใหม่", "การสังเคราะห์โปรตีน",
        "Which statement about proteins after translation is right.", "",
        "โปรตีนที่ส่งออกและโปรตีนบนเยื่อหุ้มสร้างที่ ER แบบขรุขระแล้วผ่านกอลจิ ส่วนโปรตีนไมโทคอนเดรียส่วนใหญ่สร้างที่ไรโบโซมอิสระ",
        ("หาปลายทางของโปรตีน", "ดูว่าต้องเข้าสู่ ER หรือไม่"),
        "Recast on an original cell plate; sugar is first added in the ER and trimmed or added to in the Golgi."),
    12: (4, "water-across-membranes", "ทางผ่านเยื่อหุ้มเซลล์ของน้ำ", "การลำเลียงสารผ่านเซลล์",
        "Which statement about water entering a cell is wrong.", "",
        "น้ำผ่านชั้นไขมันได้ช้า และผ่าน aquaporin ได้เร็วกว่ามาก ทั้งสองทางไม่ใช้พลังงาน",
        ("ดูว่ามีโปรตีนช่วยหรือไม่", "ดูทิศของความเข้มข้น"),
        "Recast on an original membrane."),
    13: (4, "surface-to-volume", "พื้นที่ผิวต่อปริมาตรกับการแพร่", "การลำเลียงสารผ่านเซลล์",
        "How the ratio of surface to volume affects simple diffusion.", "",
        "พื้นที่ผิวต่อปริมาตรมากขึ้น ทำให้การแพร่ส่งสารให้เซลล์ได้เร็วขึ้น",
        ("หาพื้นที่ผิวที่สัมผัสภายนอก", "หารด้วยปริมาตร"),
        "Recast on eight unit cubes; the check counts open faces."),
    14: (4, "tissue-mass-in-sucrose", "มวลของเนื้อเยื่อพืชในสารละลายซูโครส", "การลำเลียงสารผ่านเซลล์",
        "What a graph of mass change shows about two plant tissues in sucrose.", "Two falling lines; A crosses zero at 8 %, B at 2 %.",
        "เนื้อเยื่อได้น้ำเมื่อสารละลายเจือจางกว่าจุดสมดุล และเสียน้ำเมื่อเข้มข้นกว่า จุดสมดุลสูงแสดงว่าสารในเซลล์เข้มข้น",
        ("หาจุดที่เส้นตัดศูนย์ของแต่ละเนื้อเยื่อ", "เทียบความเข้มข้นที่ใช้กับจุดสมดุล"),
        "Masses in the generated graphs are illustrative."),
    15: (5, "acids-of-the-krebs-cycle", "กรดในวัฏจักรเครบส์", "การหายใจระดับเซลล์",
        "Which acid of the Krebs cycle is the substrate of an oxidative decarboxylation.", "",
        "กรดแอลฟาคีโตกลูตาริก 5 คาร์บอนถูกออกซิไดซ์พร้อมปล่อย CO₂ ได้สาร 4 คาร์บอน กรดไพรูวิกเกิดปฏิกิริยาแบบเดียวกันก่อนเข้าวัฏจักร",
        ("นับคาร์บอนก่อนและหลังขั้นนั้น", "ดูว่าสารอยู่ในวัฏจักรหรือไม่"),
        "Isocitric acid also loses CO2 while oxidised; it is not a choice and is left out of the plate."),
    16: (5, "tracing-respiration-atoms", "การติดตามอะตอมในการหายใจ", "การหายใจระดับเซลล์",
        "Where 18O from inhaled oxygen appears.", "",
        "O₂ รับอิเล็กตรอนที่ complex IV แล้วกลายเป็นน้ำ คาร์บอนของอาหารออกมาเป็น CO₂",
        ("หาปฏิกิริยาที่สารติดฉลากเข้าร่วม", "ดูผลิตภัณฑ์ของปฏิกิริยานั้น"),
        "Three more tracers added."),
    17: (5, "what-fermentation-is-for", "บทบาทของการหมัก", "การหายใจระดับเซลล์",
        "Which process fermentation keeps running.", "",
        "การหมักเปลี่ยน NADH กลับเป็น NAD⁺ ไกลโคลิซิสจึงดำเนินต่อได้โดยไม่ต้องมีออกซิเจน",
        ("หาขั้นที่ใช้ NAD⁺", "หาขั้นที่สร้าง NAD⁺ คืน"),
        "Recast on an original pathway map."),
    18: (5, "chromosome-counts-in-division", "จำนวนโครโมโซมในระยะแบ่งเซลล์", "การแบ่งเซลล์",
        "Which human stage has a different number of chromosomes.", "",
        "จำนวนโครโมโซมเท่ากับจำนวนเซนโทรเมียร์ แอนาเฟสของไมโทซิสจึงมี 92 ส่วนเมทาเฟส แอนาเฟส I และแอนาเฟส II มี 46",
        ("นับเซนโทรเมียร์", "ดูว่าซิสเตอร์โครมาทิดแยกกันหรือยัง"),
        "Counts are for one cell; drawn for 2n = 4."),
    19: (5, "crossing-over-partners", "การแลกเปลี่ยนชิ้นส่วนของโครโมโซม", "การแบ่งเซลล์แบบไมโอซิส",
        "Which statement about prophase I is wrong.", "",
        "crossing over เกิดระหว่าง non-sister chromatid ของ homologous chromosome จึงเกิดการรวมกันใหม่ของแอลลีล",
        ("ดูว่าเป็นโครโมโซมคู่เดียวกันหรือไม่", "ดูว่าเป็นโครมาทิดของแท่งเดียวกันหรือไม่"),
        "Recast on four original pairs; translocation added."),
    20: (5, "sex-chromosome-nondisjunction", "การไม่แยกของโครโมโซมเพศ", "ความผิดปกติของโครโมโซม",
        "Which statement about XXY and XYY men is wrong.", "",
        "XXY เกิดได้จากความผิดพลาดของพ่อหรือแม่ ส่วน XYY เกิดจากอสุจิที่มี Y สองแท่งซึ่งผิดพลาดในไมโอซิส II",
        ("รวมโครโมโซมเพศของไข่และอสุจิ", "ดูว่าเซลล์สืบพันธุ์ใดมีจำนวนผิด"),
        "Recast on four fertilisations; Turner syndrome added."),
    21: (6, "gametes-after-nondisjunction", "แกมีตเมื่อโครโมโซมไม่แยกจากกัน", "ความผิดปกติของโครโมโซม",
        "Chromosome numbers in the gametes after one pair fails to part in meiosis I, 2n = 12.", "",
        "nondisjunction หนึ่งคู่ในไมโอซิส I ให้แกมีต n+1 สองเซลล์และ n−1 สองเซลล์ ส่วนในไมโอซิส II ให้ n, n, n+1, n−1",
        ("หา n", "ดูว่าผิดพลาดในไมโอซิสใด"),
        "Drawn for 2n = 6; the solver also counts the printed case, 2n = 12."),
    22: (6, "gene-places-and-gametes", "ตำแหน่งยีนกับชนิดของแกมีต", "ลิงเกจและการรวมกลุ่มอย่างอิสระ",
        "How alleles of two genes on different chromosome pairs are inherited.", "",
        "ยีนบนโครโมโซมต่างคู่รวมกลุ่มอย่างอิสระ ยีนที่อยู่ใกล้กันบนแท่งเดียวกันมักถ่ายทอดไปด้วยกัน",
        ("ดูว่าอยู่โครโมโซมคู่เดียวกันหรือไม่", "ดูระยะระหว่างยีน"),
        "Linked arrangements added."),
    23: (6, "centromere-in-anaphase", "เซนโทรเมียร์กับแอนาเฟส", "การแบ่งเซลล์",
        "Which step of mitosis fails when a centromere is lost.", "",
        "เซนโทรเมียร์เป็นที่เกาะของเส้นใยสปินเดิล โครโมโซมที่ไม่มีเซนโทรเมียร์จึงเคลื่อนไปขั้วเซลล์ไม่ได้",
        ("หาตำแหน่งที่เส้นใยสปินเดิลจับ", "ดูผลในแอนาเฟส"),
        "Recast on four anaphase cells."),
    24: (6, "mutation-place-and-expression", "ตำแหน่งมิวเทชันกับการแสดงออกของยีน", "มิวเทชัน",
        "Which mutation leaves a gene with neither mRNA nor protein.", "",
        "มิวเทชันที่ promoter ทำให้ไม่มีการถอดรหัส ส่วนมิวเทชันที่ start หรือ stop codon ยังมี mRNA",
        ("ดูว่ามี mRNA หรือไม่", "ดูว่าโปรตีนผิดปกติอย่างไร"),
        "Recast on an original gene map."),
    25: (6, "dna-in-sperm-formation", "ปริมาณดีเอ็นเอในการสร้างอสุจิ", "การแบ่งเซลล์แบบไมโอซิส",
        "DNA in a dividing spermatogonium, given that in a sperm.", "",
        "สเปอร์มาโทโกเนียมที่กำลังแบ่งก่อน cytokinesis มี DNA 4 เท่าของอสุจิ",
        ("นับชุดโครโมโซม", "ดูว่าผ่านระยะ S แล้วหรือไม่"),
        "Three other cells and amounts added."),
    26: (6, "replication-without-an-enzyme", "การจำลองดีเอ็นเอเมื่อขาดเอนไซม์", "การจำลองดีเอ็นเอ",
        "Which statement about DNA replication is right.", "",
        "DNA ligase สร้างพันธะฟอสโฟไดเอสเทอร์เชื่อมชิ้น Okazaki ถ้าขาดไป สาย lagging จะขาดเป็นช่วง",
        ("บอกหน้าที่ของเอนไซม์", "ดูว่างานขั้นใดหยุด"),
        "Recast on four forks, each with one enzyme missing or none."),
    27: (6, "two-trait-test-cross", "การผสมทดสอบสองลักษณะ", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Genotype of a round red parent from the offspring of its test cross.", "",
        "ลูกของการผสมทดสอบมีสัดส่วนตามแกมีตของต้นที่ทดสอบ AaBB ให้ผลกลมแดงและผลยาวแดง 1 : 1",
        ("หาแกมีตของต้นที่ทดสอบ", "รวมกับแกมีต ab"),
        "Recast with tomato fruits."),
    28: (7, "two-genes-one-colour", "ยีนสองคู่ควบคุมสีดอก", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Share of white flowers when either dominant allele gives purple.", "",
        "AaBb × AaBb ให้ 15 : 1 เมื่อแอลลีลเด่นของยีนใดก็พอ และให้อัตราส่วนอื่นเมื่อยีนทำงานร่วมกันแบบอื่น",
        ("เขียน 9 : 3 : 3 : 1", "รวมกลุ่มที่มีลักษณะเดียวกัน"),
        "Three other ways for the genes to act together added."),
    29: (7, "genotype-and-phenotype-ratios", "อัตราส่วนจีโนไทป์และฟีโนไทป์", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Which kinds of inheritance give the same genotype and phenotype ratio when Aa is selfed.", "",
        "ถ้า Aa มีลักษณะต่างจาก AA และ aa อัตราส่วนฟีโนไทป์จะเท่ากับจีโนไทป์คือ 1 : 2 : 1",
        ("เขียนจีโนไทป์ของลูก", "ดูลักษณะของ Aa"),
        "Two other crosses added."),
    30: (7, "lethal-dominant-allele", "แอลลีลที่ทำให้ตายเมื่อเป็นฮอมอไซกัส", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "Adult offspring of two curly-winged flies when CyCy dies.", "",
        "เมื่อฮอมอไซกัสเด่นตายก่อนเป็นตัวเต็มวัย ลูกของเฮเทอโรไซกัสสองตัวจะเหลือสัดส่วน 2 : 1",
        ("เขียนลูกทั้งสี่แบบ", "ตัดแบบที่ตายออก"),
        "Three other crosses added."),
    31: (7, "bald-daughters-parents", "ศีรษะล้านกับจีโนไทป์ของพ่อแม่", "การถ่ายทอดลักษณะทางพันธุกรรม",
        "What a bald daughter tells about her parents.", "",
        "ลูกสาวศีรษะล้านเป็น B′B′ พ่อจึงต้องมี B′ และศีรษะล้าน ส่วนแม่ต้องมี B′ อย่างน้อยหนึ่งแอลลีล",
        ("เขียนจีโนไทป์ของลูก", "ไล่ว่าได้แอลลีลจากใคร"),
        "Recast on four couples; the prime on B' is lost in the text layer and read from the page."),
    32: (7, "pcr-product-length", "ความยาวของผลิตภัณฑ์ PCR", "เทคโนโลยีทางดีเอ็นเอ",
        "Length of the PCR product of two primers on a printed strand of 300 bases.", "",
        "ผลิตภัณฑ์ PCR นับจากปลาย 5′ ของ forward primer ถึงปลาย 5′ ของ reverse primer ซึ่งจับด้วยเบสคู่สม",
        ("หาตำแหน่งของ forward primer", "หาตำแหน่งที่คู่สมกับ reverse primer"),
        "Reverse primer written 3' to 5': it pairs at bases 221-230. Its own letters also occur at 251-260, which gives the wrong choice 200."),
    33: (8, "gmo-share-on-a-gel", "การอ่านเจลตรวจ GMO", "เทคโนโลยีทางดีเอ็นเอ",
        "Which sample on a gel holds the most GMO.", "Gel of six samples and a control with bands at 250 and 150 bp.",
        "เทียบแถบ GMO กับแถบของยีนที่มีในพืชทุกต้น จึงบอกสัดส่วน GMO ได้โดยไม่ขึ้นกับปริมาณ DNA",
        ("ดูแถบยีนอ้างอิง", "เทียบกับแถบ GMO ในช่องเดียวกัน"),
        "Read as the share of GMO (S6). S3 has the thickest GMO band but also the most DNA."),
    34: (8, "plasmid-insertion-site", "ตำแหน่งแทรกยีนในพลาสมิด", "เทคโนโลยีทางดีเอ็นเอ",
        "Traits of E. coli after a gene is put into the ScaI site of pUC18.", "Map of pUC18 with ScaI inside ampR.",
        "การแทรกยีนในยีนใดทำให้ยีนนั้นเสียหน้าที่ แทรกใน ampR ทำให้ไม่ดื้อ ampicillin แทรกใน lacZ ทำให้โคโลนีขาว",
        ("หายีนที่ถูกตัด", "บอกผลของการเสียยีนนั้น"),
        "Recast on a simple original plasmid."),
    35: (8, "lamarck-and-darwin", "ลามาร์กและดาร์วินกับแบคทีเรียย่อยพลาสติก", "วิวัฒนาการ",
        "How Lamarck and Darwin would explain bacteria that digest PET.", "",
        "ลามาร์กเห็นว่าสิ่งแวดล้อมทำให้แต่ละตัวเปลี่ยนแล้วถ่ายทอด ดาร์วินเห็นว่าตัวที่มีลักษณะเหมาะสมอยู่ก่อนรอดและสืบพันธุ์มากกว่า",
        ("ดูว่าลักษณะมีอยู่ก่อนหรือไม่", "ดูว่ามีการคัดเลือกหรือไม่"),
        "Recast on four populations."),
    36: (9, "restriction-maps", "แผนที่ตำแหน่งตัดบนพลาสมิด", "เทคโนโลยีทางดีเอ็นเอ",
        "Which restriction map fits a table of fragment sizes.", "Table of digests and four circular maps.",
        "จำนวนชิ้นส่วนของพลาสมิดวงกลมเท่ากับจำนวนตำแหน่งตัด ขนาดของชิ้นส่วนบอกระยะระหว่างตำแหน่งตัด",
        ("นับตำแหน่งตัด", "เทียบระยะกับขนาดชิ้นส่วน"),
        "The table alone allows more than one order of sites; the arcs as drawn point to ข."),
    37: (9, "origin-and-job-of-limbs", "โครงสร้างกำเนิดและหน้าที่ของรยางค์", "วิวัฒนาการ",
        "Which statement on the evidence for evolution is wrong.", "",
        "แขนมนุษย์กับปีกค้างคาวมีกำเนิดเดียวกัน ส่วนปีกผีเสื้อไม่ได้มาจากรยางค์ที่มีกระดูก",
        ("เทียบโครงสร้างภายใน", "เทียบหน้าที่"),
        "Recast on four pairs of limbs."),
    38: (9, "hardy-weinberg-counts", "จำนวนแกะตามสมดุลฮาร์ดี-ไวน์เบิร์ก", "พันธุศาสตร์ประชากร",
        "Number of pure white sheep in a flock in Hardy-Weinberg balance.", "",
        "สัดส่วนของลักษณะด้อยเท่ากับ q² จึงหา q และ p แล้วหา p² และ 2pq ได้",
        ("หา q จาก q²", "หา p = 1 − q"),
        "The generator gives the ratio as a picture of 100 sheep."),
    39: (10, "barriers-between-species", "กลไกการแยกเหตุการสืบพันธุ์", "การเกิดสปีชีส์ใหม่",
        "Which barrier a long style is, and what it saves.", "",
        "การแยกก่อนระยะไซโกตทำให้ไม่เกิดการปฏิสนธิ การแยกหลังระยะไซโกตทำให้ลูกผสมตายหรือเป็นหมัน",
        ("ดูว่าเกิดไซโกตหรือไม่", "ดูว่าลูกผสมสืบพันธุ์ได้หรือไม่"),
        "Recast on four barriers between plants."),
    40: (10, "hardy-weinberg-genotypes", "ความถี่จีโนไทป์ในสมดุลฮาร์ดี-ไวน์เบิร์ก", "พันธุศาสตร์ประชากร",
        "Allele frequency and percent of heterozygotes when 64 % show the dominant trait.", "",
        "ในสมดุลฮาร์ดี-ไวน์เบิร์ก สัดส่วน TT : Tt : tt เท่ากับ p² : 2pq : q²",
        ("หา q จาก tt", "ตรวจ 2pq กับ Tt"),
        "A population out of balance with the same 64 % added."),
    41: (10, "embryo-sac-stages", "การเจริญของถุงเอ็มบริโอ", "การสืบพันธุ์ของพืชดอก",
        "Which description fits an embryo sac.", "",
        "เมกะสปอร์แบ่งนิวเคลียสแบบไมโทซิส 3 ครั้งได้ 8 นิวเคลียส แล้วแบ่งเป็น 7 เซลล์ เพราะเซลล์กลางมี 2 นิวเคลียส",
        ("นับนิวเคลียส", "นับเซลล์"),
        "Recast on four stages; the 2560 plate shows only the mature sac."),
    42: (10, "flowers-to-fruits", "จากดอกสู่ผลแบบต่าง ๆ", "การสืบพันธุ์ของพืชดอก",
        "What a multiple fruit is.", "",
        "ผลเดี่ยวเกิดจากเกสรเพศเมียหนึ่งอัน ผลกลุ่มจากหลายอันในดอกเดียว ผลรวมจากหลายดอกที่เชื่อมกัน",
        ("นับดอก", "นับเกสรเพศเมียในแต่ละดอก"),
        "A bunch of separate simple fruits added as a contrast."),
    43: (10, "pollen-to-sperm", "การเกิดเรณูและสเปิร์มของพืชดอก", "การสืบพันธุ์ของพืชดอก",
        "Which description of pollen development is right in general.", "",
        "ไมโครสปอร์แบ่งแบบไมโทซิสได้ tube cell และ generative cell ซึ่งต่อมาแบ่งได้สเปิร์ม 2 เซลล์",
        ("ดูชนิดของการแบ่งเซลล์", "นับนิวเคลียส"),
        "Some plants shed three-celled pollen; the question says in general, so two cells."),
    44: (11, "meristem-places", "ตำแหน่งของเนื้อเยื่อเจริญ", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which two meristems are not found in one kind of plant.", "",
        "พืชใบเลี้ยงเดี่ยวอย่างหญ้ามีเนื้อเยื่อเจริญเหนือข้อ ส่วนไม้ต้นใบเลี้ยงคู่มี vascular cambium",
        ("หาพืชที่มีเนื้อเยื่อเจริญแต่ละชนิด", "ดูว่าซ้อนกันหรือไม่"),
        "Recast on a grass and a tree."),
    45: (11, "side-root-origin", "จุดกำเนิดของรากแขนง", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which tissue can become an apical root meristem.", "",
        "รากแขนงเกิดจากเพริไซเคิลที่กลับมาแบ่งเซลล์ แล้วแทงผ่านเอนโดเดอร์มิส คอร์เทกซ์ และเอพิเดอร์มิส",
        ("ไล่ชั้นของราก", "หาชั้นที่รากแขนงเริ่ม"),
        "Recast on an original root section."),
    46: (11, "tissues-from-the-cambia", "เนื้อเยื่อจากการเติบโตทุติยภูมิ", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which secondary cell is paired with its meristem.", "",
        "cork cambium สร้างคอร์กออกด้านนอกและพาเรงคิมาเข้าด้านใน vascular cambium สร้างโฟลเอ็มออกด้านนอกและไซเล็มเข้าด้านใน",
        ("หาแคมเบียมที่สร้าง", "ดูด้านที่สร้าง"),
        "Recast on a section through bark and wood."),
    47: (11, "cells-of-the-leaf", "เซลล์ชนิดต่าง ๆ ในใบ", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which leaf cell belongs to another tissue than the rest.", "",
        "เซลล์คุม ขน และ subsidiary cell อยู่ในเอพิเดอร์มิส ส่วน bundle sheath cell ล้อมมัดท่อลำเลียงภายในใบ",
        ("หาตำแหน่งของเซลล์", "บอกเนื้อเยื่อ"),
        "Recast on a leaf section."),
    48: (11, "monocot-and-dicot-stems", "ลำต้นพืชใบเลี้ยงเดี่ยวและใบเลี้ยงคู่", "เนื้อเยื่อและโครงสร้างของพืช",
        "How a monocot stem differs from a dicot stem.", "",
        "ลำต้นพืชใบเลี้ยงเดี่ยวมีมัดท่อลำเลียงกระจาย ลำต้นพืชใบเลี้ยงคู่มีมัดท่อลำเลียงเรียงเป็นวงและอาจมีเนื้อไม้",
        ("ดูการเรียงของมัดท่อลำเลียง", "ดูการเติบโตทุติยภูมิ"),
        "A woody and a hollow stem added."),
    49: (11, "reading-year-rings", "การอ่านวงปี", "เนื้อเยื่อและโครงสร้างของพืช",
        "What causes annual rings.", "",
        "vascular cambium สร้างไซเล็มเซลล์ใหญ่ในฤดูฝนและเซลล์เล็กในฤดูแล้ง จึงเห็นเป็นวงปี",
        ("เทียบขนาดเซลล์", "เทียบความกว้างของวง"),
        "Stems say that water limits the tree's growth."),
    50: (11, "xylem-and-phloem-cells", "เซลล์ในเนื้อเยื่อลำเลียง", "เนื้อเยื่อและโครงสร้างของพืช",
        "Which xylem cell carries water and is dead when mature.", "",
        "เวสเซลเมมเบอร์และเทรคีดลำเลียงน้ำและตายเมื่อเจริญเต็มที่ ต่างกันที่ปลายเซลล์",
        ("ดูว่าเซลล์มีชีวิตหรือไม่", "ดูผนังด้านปลาย"),
        "Tracheid added; the stem says open end walls so that only the vessel member fits."),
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
        key = f"biology.posn2569_q{number:02d}"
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
        "sheet_id": SHEET, "title": "ข้อสอบคัดเลือกค่าย 1 สอวน. ชีววิทยา ปี 2569",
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
