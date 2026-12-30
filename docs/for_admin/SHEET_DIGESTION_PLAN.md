# Sheet digestion system — plan and progress

Multi-session build. **Start every session here**: read §3 (status) and the
newest entry of §6 (session log), then pick up the first unchecked item.

| | |
|---|---|
| **Current working branches** | Main: `digest/math-entrance-scans`; private bank: `feat/primary2-text-first` (status reconciled 2026-12-02) |
| **Existing pipeline guide** | [`DIGESTING_EXAM_SHEETS.md`](DIGESTING_EXAM_SHEETS.md) (`sheetpipe`, exam path) |
| **Agent recipe** | [`.agents/skills/sheet-to-generator/SKILL.md`](../../.agents/skills/sheet-to-generator/SKILL.md) |
| **Code** | [`otk/tools/sheetpipe/`](../../otk/tools/sheetpipe/) |

---

## 1. Goal

Drop a sheet into the **sheet bank** (`openthaiknowledge-bank/`), convert it to text,
extract the knowledge it teaches, and generate verified problem sets from that
knowledge — with the bank's state visible at a glance instead of living in
per-folder handoff notes.

Non-goal: generating questions with an LLM at runtime. A model may *author*
digests, knowledge units, solvers and fact banks, but everything shipped to a
student is committed code/data that passes the gates in stage 6. That is the
repo's standing guarantee (every answer cross-checked) and this system keeps it.

## 2. Design

```
openthaiknowledge-bank/  ──1 scan────▶ otk/sheets/bank.json  (path, hash, kind, stage)
                 ──2 convert──▶ otk/sheets/<id>/digest.md + items.json
                 ──3 extract──▶ otk/sheets/<id>/knowledge.json
                 ──4 plan─────▶ coverage diff vs registry → work list
                 ──5 generate─▶ solvers (compute) | fact banks (concept) → types
                 ──6 gate─────▶ sheetpipe verify + guessability + registry tests
```

| Stage | What | Built on |
|---|---|---|
| 1 scan | Inventory every bank file: content hash, kind (`exam`/`notes`/`fact-data`), text-layer probe, layout guess, `sheet_id`, stage. Rescan preserves human-owned fields and flags changed files stale. | new `sheetpipe/bank.py` |
| 2 convert | Pluggable item splitters (`numbered` = today's; `choice-block` for rathcenter; `notes` for `.md`), Thai glyph repair, opt-in vision transcription for vector-typeset equations. Output human `digest.md` + machine `items.json`. | `extract.py` |
| 3 extract | Knowledge units: `formula` / `procedure` / `concept` / `fact-list`, with variables, level, IPST indicator, and the items that exercise each. Near-duplicate items across sheets merge. Wrong printed keys recorded. | `curriculum_*.py`, teaching_plan pattern |
| 4 plan | Diff knowledge units against the registry by indicator/topic → *covered* / *new* / *extends type X*. | `REGISTRY`, `curriculum_*.py` |
| 5 generate | Compute units → existing solver contract (`solve`/`check`/`VARIANTS`). Concept units → declarative fact-bank format + generic types (which-belongs, odd-one-out, match, classify). | `olympiad.py`, `science_wave_*`, `distractors.py` |
| 6 gate | Existing checks, plus stage bookkeeping in `bank.json`. | `test_sheetpipe.py`, guessability tests |

### Key decisions

| Date | Decision | Why |
|---|---|---|
| 2026-09-30 | LLM at authoring time only | Keeps "every shipped answer is cross-checked" |
| 2026-09-30 | `bank.json` lives in `otk/sheets/` (tracked); bank root is configurable (`--root` / `SHEET_BANK`) | Progress state must be versioned, and a checkout may lack the PDFs (CI, or before `git lfs pull`) |
| 2026-09-30 | **Bank PDFs are tracked with Git LFS** (user decision). `.gitignore` un-ignores `openthaiknowledge-bank/**/*.pdf`, and `.gitattributes` routes them to LFS | 317 files, ~390 MB. Plain git would put that in every clone's history. CI checks out without LFS; `bank.present()` treats pointer files as absent |
| 2026-09-30 | Bank entries keyed by bank-relative POSIX path; mechanical fields recomputed on scan, `sheet_id`/`stage`/`note` preserved | Rescans must never erase human/agent progress |
| 2026-09-30 | Digests are committed under `openthaiknowledge-bank/_digest/` (3.6 MB for rathcenter), not under `otk/sheets/` | They are the only version-controlled form of a sheet's text, since the PDFs are gitignored. A digest is not a Python package, so it stays out of `otk/sheets/`, which is only for sheets with solvers. The bank scan skips `_`-prefixed folders |
| 2026-09-30 | Font repair is learned per document with a word-frequency model, not a fixed table | The same ASCII letter means different marks in different PDFs (`U` is `่` in some and `้` in others), and dictionary membership alone picks rare words (`ครั่ง`, `ทั่ง`) |

## 3. Status

Phases in build order. Check an item only when its tests pass.

### Biology POSN 2560 bank — complete, 2026-12-25

- Branch: `digest/posn2560-biology`, here and in the bank repository.
- Source: `biology/level/upper-secondary/posn-biology/posn1-60-biology.pdf`, 26 pages, 130 multiple-choice questions, no answer key. The Thai text layer is garbled, so pages are read as renders.
- **130/130 complete:** every question has a solver, a generator with an original plate, named mistakes and a knowledge unit. The bank entry is `generated`.
- `docs/for_admin/sheet_digestion_biology2560.py` writes the sheet record, knowledge units and private digest; add a wave by adding rows to its `ITEMS`.

### Chemistry POSN 2562 bank — complete, 2026-12-09

- Branch/worktree: `codex/posn-chemistry-2562`, `.worktrees/posn-chemistry-2562/`.
- Source: `chemistry/level/upper-secondary/posn-chemistry/posn1-62-chemistry.pdf`, 17 pages, 60 multiple-choice and 15 written questions. Extraction counted all 75. Its public mirror matched the bank LFS object's SHA-256 exactly when private Git LFS credentials were unavailable.
- **66/75 reviewed:** all Part I questions 1–60 and Part II questions 61–66 have independent solvers, three variants each, generators, named mistakes, and knowledge claims. The private digest contains concise paraphrases of those sixty-six; public sheet metadata contains only reviewed items. The q12 reaction table was checked against its figure crop and restated in text.
- **75/75 complete (2026-12-09):** written questions 67–75 are added: C–Cl bond count, N–O cations and O–Cl anions from configurations, air-bag N₂ volume, vapour molar mass, mass percentage in XZ₂, two-step yield, nitrate mass balance for impurity, mixed-solution [Cl⁻], and the molecular formula from boiling-point elevation. The paper has no answer key; every answer was solved and checked by a second route (see the session entry in §6).
- Q3's source assumes adjacent electronic gaps shrink as n rises; the generated question states the hydrogen-like model explicitly. Questions 17 and 25 were read from their page figures and recast as textual structures. Q20 narrows the oxoanion claim to exclude O–F and O–O bonds. Q32, Q36 and Q39 figures were read from rendered pages and expressed in the stems; Q35 supplies Z vapor pressure and states the vapor-curve assumption used for its boiling order. Q54 names benzene as the requested solute; Q61 uses the verified Tc configuration; Q62 specifies an average N oxidation state in N₂O; Q64 records all three net ionic equations; Q66 transcribes the bond-energy table. The bank entry remains `PARTIAL 66/75` at the converted stage. Targeted wave checks passed; the full suite is deferred until all 75 questions are digested.

### Chemistry POSN 2561 bank — complete, 2026-10-21

- Branch/worktree: `codex/posn-chemistry-2561`, `.worktrees/posn-chemistry-2561/`.
- Source: `chemistry/level/upper-secondary/posn-chemistry/posn1-61-chemistry.pdf`, 18 PDF pages. The paper declares 75 questions: 60 multiple-choice and 15 written; extraction found all 75. Every item was reviewed, independently solved, claimed by a knowledge unit, and linked to a generator. **75/75 complete.**
- MC1's E⁻, G and A⁺ all have 18 electrons; isotope mass numbers are irrelevant. MC2 gives Z=13 and A=27. MC3's C line (434 nm) has more photon energy than B (486 nm). MC3 says “five lines” but lists four, so the adaptation says four.
- MC4's only always-true claim is that Z has more than six electrons in its second shell; the adaptation says “always” explicitly. MC5 selects fluorine. MC6's false comparison is K < Ca for IE₂; the close Se < Br comparison was checked against NIST ionization data.
- MC7's mixed atomic/ionic radius comparison depends on a radius convention; its adaptation supplies the specific table used. MC8's false order places Ca above As for IE₁; its adaptation supplies measured property values and specifies grey arsenic melting under pressure. MC9 pairs SO₃ with Na₂O to give an acid and a base in water.
- MC10 identifies MgI₂ from the violet iodine extract and hot-water metal reaction. MC11 identifies P from its −3 to +5 oxidation-state range; only positive oxidation states in its oxides is true. MC12 selects dichromate and FeCl₃ as the colored pair. The original Cl₂O distractor has concentration-dependent solution color, so the adaptation uses NaCl.
- MC13's table identifies Mg²⁺, K⁺ and Ba²⁺ from carbonate and sulfate precipitates. MC14 selects Cr(III) over Fe(II) among the actual complexes; MnO₂ is excluded because it is not a coordination complex. MC15 specifies β⁻ to distinguish it from positron emission.
- MC16's four graphs are restated as mass values at zero, one and two half-lives; only the parent-decay curve has the expected 100%, 50%, 25% progression. MC17 is helium-3 plus deuterium fusion. MC18's basic-oxide pair is Ca and Rb.
- MC19 identifies Ga from the 2:3 chlorine ratio, water inertness and colorless acid solution. MC20's printed intended water reaction is missing coefficients and therefore has no correct choice as written; the adaptation balances it. MC21's N≡C–C≡N structure has one single bond, two triple bonds and two lone pairs.
- MC22 contrasts nonpolar CS₂ with network SiO₂; the silica property statement is true. MC23 has statements 1 and 3 true for gaseous SbCl₅, SiH₄ and TeF₆. MC24's fully water-soluble covalent group is ethanol, HF and acetic acid.
- MC25's extraction table supports C being more polar than B; it does not establish exact functional groups or prove B is nonpolar, so the adaptation phrases conclusions as trends and possibilities. MC26's order is butane, ether, ethanol by increasing boiling point; the adaptation specifies a cooled liquid starting mixture. MC27's octet pair is BF₄⁻ and CO₃²⁻; NO₂ is an odd-electron radical and XeF₄ has an expanded octet.
- MC28's fourth N–H bond in NH₄⁺ is equivalent to the other three once the ion forms. MC29 picks bent SO₂ against three linear gas-phase molecules. MC30 picks gaseous PCl₅ because its smallest axial-equatorial angle is 90°; NIST measured SOCl₂ at 96.1° and the other two have larger angles.
- MC31 pairs weakly polar PH₃ with H₂S; every other pair contains a molecule with no permanent dipole. MC32 has statements 1 and 3 true: carbonate C–O bonds are longer than CO₂'s, BF₃ is nonpolar, and CF₄ boils below CHF₃. MC33 gives 60% initial H₂ and now has independently balanced numerical variants.
- MC34 gives Zn from 0.020 mol BaSO₄ and 161 g/mol ASO₄. MC35 requires 36 m³ O₂, hence 180 m³ air at 20% O₂. MC36 requires 18 g Mg for 4.48 L NH₃ at 40% nitride yield. Each of these has numerical variants checked by a second route.
- MC37 leaves 3.50 mmol carbonate in 100 mL, or 0.0350 mol/L. MC38 solves the Al/Zn mass and H₂ balances for 24.9% Al. MC39 adds initial Fe³⁺ to oxidized Fe²⁺, yielding 0.0515 mol/L. Each has independently checked numerical variants.
- MC40 gives 0.450 mol NaBH₄ after balancing the diborane reaction and accounting for 70% yield. MC41 produces 8/5 mol N₂ per mol NaN₃ across two reactions: the source’s 49 g choice is closest to the 49.5 g calculation with its printed R. MC42 needs three H⁺ per formula unit of trona, or 48.0 mL of 0.125 M acid.
- MC43 balances 4KO₂+2CO₂→2K₂CO₃+3O₂ and finds KO₂ limiting, yielding 168 cm³ O₂. MC44 uses mass per litre and molarity to identify H₃PO₄. MC45 counts 49 mmol Na⁺ in 70 mL, or 0.70 mol/L.
- MC46 uses four HCl per Cl₂ and the 36.5% mass fraction to obtain 20.0 g of acid solution; its wording now distinguishes solution from pure HCl. MC47 leaves 0.708 M acetic acid after NaHCO₃ consumes 0.050 mol. MC48 counts 0.0008 mol OH⁻ from the Ba(OH)₂ stock before adding 20.0 mL of NaOH stock.
- MC49 gives about 158 g/mol from benzene boiling-point elevation. MC50 transfers 0.5 m molality from solvent A’s freezing depression to solvent B’s boiling rise, giving 65.0°C. MC51 uses both water constants to obtain 4 m and 72.0 g of X. The adaptations state the nondissociation assumption behind the source answers.
- The private bank digest contains concise paraphrases of all 75 questions. Figures were read from the source during review; no source artwork or copied question text ships in the public repository. The bank entry is `green`.
- The requested cadence was targeted tests for each wave and one full suite after all 75 items were digested.

### Chemistry POSN bank — waves 1–23, 2026-10-21

- Branch/worktree: `codex/posn-chemistry-2560`, `.worktrees/posn-chemistry-2560/`.
- First source: `chemistry/level/upper-secondary/posn-chemistry/posn1-60-chemistry.pdf`, 19 pages,
  60 multiple-choice questions plus 10 written questions. Written questions
  restart at 1 and use internal numbers 61–70.
- All 70 were reviewed against the source, solved independently, claimed by
  knowledge units, and linked to generators. **70/70 complete.**
- `otk/sheets/posn2560_chemistry/sheet.json` contains the complete paper;
  `sheetpipe verify` passed 70/70 solvers and 213 variant runs. Knowledge
  coverage is 70/70 and the bank entry is `green`.
- Source MC3's diagram maps 97 nm to n=4; the generator gives n explicitly
  and specifies an ensemble with all cascades. MC4 returns (Z,A)=(12,22).
  MC6 gives cobalt(III), [Ar]3d6. Figures are restated in words, with no static
  source artwork shipped. Full copied text remains in the private bank.
- Extraction normalized the written heading `9 .` to `9.`; the count check
  confirms 60+10, rather than silently losing written questions 9 and 10.
- Maintainer test cadence: one targeted batch after each chemistry wave,
  including the changed keys, solver checks, provenance, safety, golden draws,
  curriculum/stage/layout checks and Ruff. The full suite is run after the
  complete-sheet wave; the first batch's full run is historical.
- MC1's diagram has the positive ray behind the cathode and electrons behind
  the anode. MC2's Ts oxidation states are model predictions, not measured
  properties. MC5's specified Mg²⁺ and P³⁻ differ in occupied shell count.
  These adaptations state their model assumptions in the generated prompts.
- MC7 compares free-atom/ion unpaired counts; MC8's adaptation names the
  group-2 metal explicitly. MC9's page image shows that S, Cl and Au are
  underlined; the plain-text extraction omits those underlines.
- MC10's diagram B violates Hund's rule. MC11's printed options have no
  correct pair of rankings: the corrected generator uses Ga>As>P>O for
  empirical radius and O>P>As>Ga for first ionization energy. MC12 gives
  Ca and Cl for ions isoelectronic with Ar. The MC11 source discrepancy is
  documented in its sheet record and solver; no printed choice was adopted.
- Next: choose the next chemistry sheet in the bank.

Maintainer cadence (2026-11-16): for sets-only sheet digestion, implement roughly ten new generators before running the combined checks and reporting the batch. Verify source answers while digesting; keep the existing required checks.

### Physics POSN bank — 2026-10-17

**Current status — 2026-12-09:** all 33 manifest papers complete.

| Paper group | Status | Verified generators / variants | Remaining work |
|---|---|---|---|
| Nine camp-1 selection papers, 2560–2562 and 2564–2569 | Complete | See individual records below | None |
| TPhO 2545–2565 | Complete | See individual records below | None |
| TPhO 2566 | Complete; both question entries green | 48 / 144 | None; full-suite issues resolved by focused reruns |
| TPhO 2567 | Complete; both question entries green | 44 / 132 | None |
| TPhO 2569 | Complete; both question entries green | 37 / 111 | None |

The POSN physics manifest is fully digested. The counts for 2567 cover reviewed items only, not the
whole paper. Wave-by-wave evidence and validation follow below and in §6.

- Scope: `physics/level/upper-secondary/posn-physics/MANIFEST.json` lists 33 papers (135 PDF components,
  including national theory/practical papers and answer files).
- `physics/level/upper-secondary/posn-physics/posn1-60-physics.pdf`: all 30 questions transcribed,
  independently solved, mapped to knowledge, and linked to 30 generators in
  `otk/sets/physics/olympiad/posn2560.py`. Part 2 restarts at 1 in the
  source; it is numbered 21–30 in the solver package.
- Validation complete: 30/30 solvers, 90 variant cross-checks, 30/30 knowledge
  coverage, Ruff clean. One completed-sheet full run followed by focused
  repairs; the final focused batch passed all 4,277 checks.
- Test cadence requested by the maintainer: one targeted batch per wave;
  full suite only when a sheet is completely digested. Waves here cover
  6, 10, and 14 items. The final batch exposed a shortest-choice cue in
  item 8, corrected before the completed-sheet full run.
- `physics/level/upper-secondary/posn-physics/posn1-61-physics.pdf`: all 30 questions transcribed,
  independently solved, claimed by 29 knowledge units, and linked to 30
  generators in `otk/sets/physics/olympiad/posn2561.py`. Internal items 21–30
  preserve the ten restarted Part 2 numbers in their provenance. The single
  completed-sheet full run passed: 29,421 passed, 2 skipped (24m57s).
- `physics/level/upper-secondary/posn-physics/posn1-62-physics.pdf`: all 26 questions (15 MC, 10 short
  answers, one worked problem) are transcribed, independently solved, and
  linked to 26 generators and knowledge units. The equal-source circuit reuses
  the existing signed three-branch circuit unit; 25 units are new.
- `physics/level/upper-secondary/posn-physics/posn1-64-physics.pdf`: a scan with no text layer and no answer
  key. All 30 questions (25 MC, 5 short answers) are hand-transcribed, solved
  and independently checked, and linked to 30 generators in
  `otk/sets/physics/olympiad/posn2564.py`. 27 knowledge units are new; items
  8, 11 and 26 reuse the ring-field, steady-RC and signed-circuit units.
- `physics/level/upper-secondary/posn-physics/posn1-65-physics.pdf`: also a scan with no answer key; all 30
  questions (25 MC, 5 short answers) are transcribed, solved, independently
  checked and linked to 30 generators in `otk/sets/physics/olympiad/posn2565.py`.
  26 knowledge units are new; items 8, 9, 23 and 30 reuse existing units.
- `physics/level/upper-secondary/posn-physics/posn1-66-physics.pdf`: 28 questions (20 MC, 7 short answers,
  one worked problem), maths printed as pictures, no answer key; all are
  transcribed, solved, independently checked and linked to 28 generators in
  `otk/sets/physics/olympiad/posn2566.py`. 26 knowledge units are new; items 12
  and 24 reuse the ring-field and steam-volume units.
- `physics/level/upper-secondary/posn-physics/posn1-67-physics.pdf`: 16 questions (15 short answers, one
  worked problem), maths printed as pictures, no answer key; all are
  transcribed, solved, independently checked and linked to 16 generators in
  `otk/sets/physics/olympiad/posn2567.py`. 12 knowledge units are new; items 1,
  8, 10 and 16 reuse existing units. This completes the camp-1 selection
  papers 2560–2567 in the manifest (there is no 2563 paper).
- `physics/level/upper-secondary/posn-physics/posn1-68-physics.pdf`: 25 short-answer questions, maths
  printed as pictures, no answer key; all are transcribed, solved,
  independently checked and linked to 25 generators in
  `otk/sets/physics/olympiad/posn2568.py`. 18 knowledge units are new (items 20
  and 21 share one); items 2, 4, 13, 16, 18 and 19 reuse existing units.
- `physics/level/upper-secondary/posn-physics/posn1-69-physics.pdf`: 10 eight-choice MC and 20 short answers;
  Part 2 restarts at 1 and is numbered 11–30 (provenance keeps "ตอนที่ 2 ข้อ k").
  All 30 are transcribed, solved, independently checked and linked to 30
  generators in `otk/sets/physics/olympiad/posn2569.py`. 17 knowledge units are
  new; 13 items reuse existing units.
- All nine camp-1 selection papers in the manifest (2560–2562, 2564–2569) are
  digested.
- National olympiad (TPhO) papers: each folder holds a theory paper (often in
  Thai and English), an official solution, and an experimental paper. One
  sheet per year: every answerable sub-part of the theory paper is an item,
  and the experimental paper's theory parts are items with synthetic data.
  Duplicate-language versions and solutions are indexed as `ignored` with a
  note; the solution confirms each independently derived answer.
- `physics/level/upper-secondary/posn-physics/tpho-45-physics/` (TPhO 1, 2545): 14 theory sub-parts and 3
  experiment parts → 17 generators in `otk/sets/physics/olympiad/tpho2545.py`.
- `physics/level/upper-secondary/posn-physics/tpho-46-physics/` (TPhO 2, 2546): 16 theory sub-parts and 5
  experiment parts → 21 generators in `otk/sets/physics/olympiad/tpho2546.py`.
- `physics/level/upper-secondary/posn-physics/tpho-47-physics/` (TPhO 3, 2547): 12 theory sub-parts and 3
  experiment parts → 15 generators in `otk/sets/physics/olympiad/tpho2547.py`.
- `physics/level/upper-secondary/posn-physics/tpho-48-physics/` (TPhO 4, 2548): 16 theory items and 3
  experiment parts → 19 generators in `otk/sets/physics/olympiad/tpho2548.py`.
- `physics/level/upper-secondary/posn-physics/tpho-49-physics/` (TPhO 5, 2549): 11 theory sub-parts and 3
  experiment parts → 14 generators in `otk/sets/physics/olympiad/tpho2549.py`.
- `physics/level/upper-secondary/posn-physics/tpho-50-physics/` (TPhO 6, 2550): 12 theory items and 4
  experiment parts → 16 generators in `otk/sets/physics/olympiad/tpho2550.py`.
- `physics/level/upper-secondary/posn-physics/tpho-51-physics/` (TPhO 7, 2551): 13 theory items and 2
  experiment parts → 15 generators in `otk/sets/physics/olympiad/tpho2551.py`.
- `physics/level/upper-secondary/posn-physics/tpho-52-physics/` (TPhO 8, 2552): 12 theory items and 4
  experiment parts → 16 generators in `otk/sets/physics/olympiad/tpho2552.py`.
- `physics/level/upper-secondary/posn-physics/tpho-53-physics/` (TPhO 9, 2553): 11 theory items and 3
  experiment parts → 14 generators in `otk/sets/physics/olympiad/tpho2553.py`.
- `physics/level/upper-secondary/posn-physics/tpho-54-physics/` (TPhO 10, 2554): 16 theory items and 4
  experiment parts → 20 generators in `otk/sets/physics/olympiad/tpho2554.py`.
- `physics/level/upper-secondary/posn-physics/tpho-55-physics/` (TPhO 11, 2555): 13 theory items and 5
  experiment parts → 18 generators in `otk/sets/physics/olympiad/tpho2555.py`.
- `physics/level/upper-secondary/posn-physics/tpho-56-physics/` (TPhO 12, 2556): 17 theory items and 4
  experiment parts → 21 generators in `otk/sets/physics/olympiad/tpho2556.py`.
- `physics/level/upper-secondary/posn-physics/tpho-57-physics/` (TPhO 13, 2557): 12 theory items and 5
  experiment parts → 17 generators in `otk/sets/physics/olympiad/tpho2557.py`.
- `physics/level/upper-secondary/posn-physics/tpho-58-physics/` (TPhO 14, 2558): 13 theory items and 4
  experiment parts → 17 generators in `otk/sets/physics/olympiad/tpho2558.py`.
- `physics/level/upper-secondary/posn-physics/tpho-59-physics/` (TPhO 15, 2559): 19 theory items and 4
  experiment parts → 23 generators in `otk/sets/physics/olympiad/tpho2559.py`.
- `physics/level/upper-secondary/posn-physics/tpho-60-physics/` (TPhO 16, 2560): 18 theory items and 2
  experiment parts → 20 generators in `otk/sets/physics/olympiad/tpho2560.py`.
- `physics/level/upper-secondary/posn-physics/tpho-61-physics/` (TPhO 17, 2561): 19 theory items and 3
  experiment parts → 22 generators in `otk/sets/physics/olympiad/tpho2561.py`.
- `physics/level/upper-secondary/posn-physics/tpho-62-physics/` (TPhO 18, 2562): 18 theory items and 6
  experiment parts → 24 generators in `otk/sets/physics/olympiad/tpho2562.py`.
- `physics/level/upper-secondary/posn-physics/tpho-63-physics/` (TPhO 19, 2563): 15 theory items and 5
  experiment parts → 20 generators in `otk/sets/physics/olympiad/tpho2563.py`.
- `physics/level/upper-secondary/posn-physics/tpho-64-physics/` (TPhO 20, 2564): 24 theory items and 5
  experiment parts → 29 generators in `otk/sets/physics/olympiad/tpho2564.py`.
- `physics/level/upper-secondary/posn-physics/tpho-65-physics/` (TPhO 21, 2565): 17 theory items and 5
  experiment parts → 22 generators in `otk/sets/physics/olympiad/tpho2565.py`.
- TPhO 2566 first wave (2026-12-02): theory problem 1 a–i has nine independently checked solvers, 27 variants, nine seeded generators and nine knowledge claims. Questions pp. 1–3 and solutions pp. 1–4 were rendered and reviewed. The public question/solution mirrors match the bank LFS SHA-256 objects exactly. The entry remains `converted` and explicitly PARTIAL; theory problems 2–3 and the experimental paper are pending.
- TPhO 2566 second wave (2026-12-02): all Faraday-effect parts 2 a–k are reviewed, with twelve further generators (part h splits rotation and carrier wave number). Total: 21 verified solvers/generators, 63 numerical variants and 20 knowledge units. Source question pp. 4–10 and solution pp. 5–9 were rendered and reviewed. The paper remains explicitly PARTIAL at converted stage.
- TPhO 2566 third wave (2026-12-02): all Quantum Capacitance parts 3 a–l are reviewed, with thirteen new generators (part j splits n0 and n(V)). All three theory problems now have 34 verified solvers/generators and 102 numerical variants. Question pp. 11–14 and solution pp. 10–13 were rendered and reviewed. The whole paper remains explicitly PARTIAL because experimental parts are pending.
- TPhO 2566 experimental wave (2026-12-02): all 9 question pages and 11 solution pages reviewed; fourteen generators cover static self-weight/uncertainty, normal/beat fits, and effective-mass design/analysis. **TPhO 2566 complete:** 48 verified solvers/generators, 144 variants and 48/48 knowledge claims. Synthetic readings, hand-line versus OLS fits, and ideal versus measured beta are explicitly distinguished. Full repository validation and focused repairs are complete; both question bank entries are green.
- TPhO 2567 first wave (2026-12-02): theory problem 1 a–j has eleven independently checked solvers/generators (f splits reflected speed and impulse), 33 variants and 11/11 knowledge claims. Question pp. 1–3 and solution pp. 1–5 were rendered and reviewed; both mirrors match bank SHA-256 objects. The paper stays explicitly PARTIAL at converted stage.
- TPhO 2567 Z-pinch wave (2026-12-02): all parts 2 a–g reviewed, with nine further generators (c splits the gradient coefficient and signed gradient; g splits thermal pressure and current). Total: 20 independently checked solvers/generators, 60 variants and 20/20 knowledge claims. Question pp. 4–6 and solution pp. 6–11 reviewed. The paper remains explicitly PARTIAL at converted stage.
- **31 of 33 manifest papers complete. Next: TPhO 2567 theory problem 3 (properties of matter), question pp. 7–10**, then the experimental paper. TPhO 2569 remains pending.

### Phase 1 — bank index & status board ✅ (session 1)
- [x] `sheetpipe/bank.py`: scan, classify, PDF probe (pages, text chars, layout guess, glyph-damage count), duplicate detection
- [x] `sheetpipe bank scan|status|set|prune` CLI
- [x] Link existing `otk/sheets/*/sheet.json` (`source_pdf`) to bank entries (and their byte-identical copies); derive stage from verify results
- [x] Tests: `otk/tests/test_sheetpipe_bank.py` (13, incl. a consistency check on the committed index)
- [x] First real scan committed as `otk/sheets/bank.json`; known hand-digested files annotated with `bank set`

**Usage**
```bash
python -m otk.tools.sheetpipe bank scan                   # needs `git lfs pull` first
python -m otk.tools.sheetpipe bank status                 # summary table
python -m otk.tools.sheetpipe bank status "mathematics/level/upper-secondary/rathcenter/1-*"   # records matching a glob
python -m otk.tools.sheetpipe bank set "<path|glob>" --stage converted --sheet-id x --note "…"
```
A first scan of the full bank takes ~3 min (PDF probing); rescans only
re-probe files whose hash changed. Pass `--reprobe` after changing the probe
itself; it refreshes the mechanical fields without marking anything stale.

### Phase 2 — convert (unlocks rathcenter's 305 PDFs)
- [x] `choice-block` splitter (session 1): `choiceblock.py`. It cuts questions by margin-label geometry (labels are narrow blocks at x≈72, emitted at the page end), reads each band top to bottom, and takes the tag, choices (including stacked-math choices), answer and solution. Answers come from the second label run (the solutions), anchored by tag so that a dropped solution label does not merge two answers. Tests: `test_sheetpipe_choiceblock.py`.
- [x] `sheetpipe convert <bank path|glob>` (session 1): `convert.py` writes `openthaiknowledge-bank/_digest/<bank path>.json` + `.md` and sets the bank stage to `converted` with an `items` count. It has run on all of rathcenter: **173 files → 1,071 questions**, 98% with answers.
- [x] Thai glyph repair (session 1). There are two layers:
  - `thai.normalize`, a table: `9` for `้`, PUA tone marks, and OCR's split `ำ`.
  - `fontfix.py`, glyph level, learned per document and font: ASCII→tone-mark maps (`L/M/Q`→`่`, `U/9/1`→`้`, `K`→`็`, `f`→`์`), scored with a TNC unigram model from PyThaiNLP. It also handles Cordia's `า`→`ำ` swap and the zero-width-nikhahit `ำ` (`จ ำนวน`, `ก าหนด`, `น ้า`).
  - Result: 6,503 hits cut to 16 across the bank. `test_sheetpipe_fontfix.py` covers it.
- [x] OCR for scanned pages (session 1): `ocr.py` uses Tesseract `tha+eng`, `--psm 6`. `extract`/`scaffold` OCR only pages with no text layer; `sheetpipe ocr <pdf>` runs it standalone.
- [ ] **Latin-1-for-consonant damage**. It appears on the `(สสวท)` answer-key pages (IPST คู่มือครู): `üิชา` = วิชา, `ý` = ศ, `ÿ` = ส, `þ` = ษ, `Ā` = ห. Plan: extend `fontfix` so that the wedged-character learner also takes Latin-1/Extended-A characters, with Thai consonants as candidates.
- [x] **Separate answer keys** (session 1): `answerkey.py`, for the nine `(rath)` trig notes and `(rath) เฉลย.pdf`.
  - A new owned bank field, `answer_key`, is set with `sheetpipe bank set <glob> --answer-key <key path>`. `convert` then splits that sheet with `answerkey`, whatever its layout, and skips the key file itself.
  - Both sides restart sub-numbering under every item, so the exercise side decides the structure. An item is the next number whose own line is Thai, or a bare number whose text carries a question word or exam tag. Everything else numbered is a sub-item. The key is read against that structure, and a section counts only if every key token is consumed.
  - Sections match by title. The running header is stripped at most once per page, because the chapter name is also a section title.
  - Items citing an exam (`[PAT 1 (ต.ค. 55)/9]`) become choice questions with that tag.
  - **Result: 283 questions, 276 answered.** All 12 exercise blocks align with their key sections. Key section `ตาราง` has no exercise block.
  - Knowledge sources gained a third form, `{"sheet": path, "section": title}`, which claims a whole section.
  - Known noise: sidebar formula boxes can leak into a stem, and stacked fractions read as "1 2".
  - Tests: `test_sheetpipe_answerkey.py`.
- [ ] **Numbered splitter + OCR** for the 74 `numbered` `(สสวท)` files. Their exercise pages are photos, and their answer pages are teacher's-manual text full of equation-editor debris (`114\n8 114\n7`) plus Latin-1 consonant damage. OCR can't read the maths on the photos, so these are transcribed by eye instead (below) rather than split.
- [ ] Sectioned splitter: numbering that restarts per part (Faii's five ตอน), with inline answer keys
- [x] **`book` layout, the 23 `🍰` lecture books** (session 1). Each book is notes, then `แบบฝึกหัด` blocks, then its answer key bound at the back. `sheetpipe bank set "mathematics/level/upper-secondary/rathcenter/*/🍰*" --answer-key self` marks this, and `answerkey.split` reads the key region after the last exercise block. A key title counts only if it also heads a section of the notes.
  - The trig book is the nine `(rath)` notes bound together, so it is marked `ignored` rather than digested twice.
  - Structure is decided by `align`, a small DP that labels numbered lines item / sub-item / choice / noise to best match the key. It replaced a greedy Thai-text rule, which answered only 70% of book items.
  - **Result: 22 books, 2,267 questions, 2,153 answered (95%).** The conic book is the weakest (47/78): worked-example sidebars with their own numbered Thai steps, and a section split across two `แบบฝึกหัด` headings.
  - The books' ~200 exercise sections are claimed by `{"sheet", "section"}` sources (the mapping, as a re-runnable script, is `docs/for_admin/sheet_digestion_book_sections.py`). 20 new units cover basics the exam chapters never needed: set basics, vector basics, complex arithmetic, derivative rules, circle and conic standard forms, and so on.
  - Three gaps got new sets in `math_bank_notes.py`: `sigma_sums_m6`, `radical_equation_m4` (extraneous roots and infinite nested radicals) and `stars_bars_m5`. A fourth gap, operations defined in the notes themselves (e.g. a * b = a + b − ab; the notes call this `การสร้างเครื่องหมายใหม่`), is recorded in the unit's note; there is no ม.4 stage node for it yet.
  - **All of rathcenter now stands at 3,617/3,617 converted questions claimed, with 0 units uncovered.**
- [ ] `notes` splitter for `.md` banks
- [~] **Transcription by eye for picture-maths sheets** (session 2): `transcript.py`. User decision: the pages are read in session (render, read, write), not through a model API.
  - A transcript lives at `openthaiknowledge-bank/_transcribed/<bank path>.md`. `convert` prefers it to any splitter, needs no PDF, and marks the digest `"transcribed": true`. The format is in the module docstring: `# section`, `> lead`, `n.` items, `k)` sub-items, `= answer`, `(n)` choices, `@pN` pages, `{figure}`, trailing exam tags.
  - Sub-items become their own questions with section `"<title> <n>.<k>"`, the answer-key convention. Knowledge sources gained `"number"`, so `{"sheet", "section": "แบบฝึกหัดท้ายบท", "number": 9}` claims one exercise and its subs (the chapter-end exercises mix topics).
  - Every transcribed answer is checked: SymPy for algebra, a numeric scan where SymPy stalls. Where the teacher's manual is wrong or answers another version of the question, the transcript says so in a `<!-- -->` line and carries the computed answer.
  - **Workflow (reusable): the `sheet-bank` skill (`.agents/skills/sheet-bank/SKILL.md`) runs the whole bank loop, and the `sheet-transcriber` subagent (`.claude/agents/sheet-transcriber.md`) transcribes one file.** The main session dispatches one subagent per file, a chapter at a time, then spot-checks, converts, claims and commits. CLI: `sheetpipe transcript todo` (what is left), `transcript pages <path> --render` (photo vs answer pages, PNG renders), `transcript check <glob>`. Measured: about 40k tokens and a minute per 2-page exercise file, 2–4× cheaper than reading in one long session (whose cost is dominated by re-reading its own history). No model API is used.
  - Progress: every picture-maths file is transcribed and claimed (97 files, 3,455 questions); `sheetpipe transcript todo` is empty and every converted question in the bank (7,072) is claimed by a knowledge unit with a problem set.
  - Manual errors found so far, each noted in its transcript: logic 2.2 1.4 and 1.12 (false-hypothesis implications marked false), conics ท้ายบท 25 (64y²/3 for 64y²/5), exponentials ท้ายบท 8.9 (missing x < 1), radicals 6.2 (6.1's answer repeated), sets 3.9ก 2.5–2.6, midpoints 6 (only one median endpoint), complex 1.5 2.6 (−π/12 rewritten as 11π/12), complex ท้ายบท 10.4 (sign and 3¹⁰⁰ dropped).
  - Tests: `test_sheetpipe_transcript.py`.

**Convert usage**
```bash
python -m otk.tools.sheetpipe convert "mathematics/level/upper-secondary/rathcenter/*"
```
It takes ~3 min for all of rathcenter. Files that are not `new`/`converted` are
skipped unless `--force` is passed. Other layouts are reported as skipped,
with the reason.

### Phase 3 — knowledge units ✅ (session 1)
- [x] Schema, loader and validator in `sheetpipe/knowledge.py`; the data lives in `otk/knowledge/<subject>/<topic>.json` (the schema is in the module docstring).
  - Sources name questions by **exam tag** (stable across the compilations that repeat a question), or by `{sheet, item}` when a question has no tag.
  - `knowledge validate` checks sources, `covered_by` keys, prerequisites and cycles, per-kind fields, and topic names.
- [x] `knowledge coverage [glob] [--mark]`: shows which converted questions no unit claims; `--mark` advances fully mapped sheets to `extracted`.
- [x] Reference topic **probability**: 15 units (11 probability, 2 counting, 1 permutation) account for all 59 converted probability questions (50 distinct exam questions). The units' notes record wrong-looking keys and traps.
- Tests: `test_sheetpipe_knowledge.py`.

**How to author a topic** (the loop for the next topics):
1. `sheetpipe knowledge coverage "mathematics/level/upper-secondary/rathcenter/<n> *"` lists the unmapped questions.
2. Read the `.md` digests. Write units in `otk/knowledge/math/<topic>.json`, one per distinct skill, with sources by tag. Use the registry's topic string.
3. Set `covered_by` only after sampling the candidate type (`generate(key)`) and confirming it practises the unit. A same-topic type often drills something narrower.
4. `knowledge validate` → 0 problems; `knowledge coverage … --mark`.

### Phase 4 — coverage diff ✅ (session 1)
- [x] `sheetpipe plan [topic] [--all] [--mark]` lists units with no problem set, most-exercised first. Each comes with same-topic registry types to check: school types before olympiad ones, nearest grade first. `--mark` advances `extracted` sheets whose units are all covered to `generated`.

### Phase 5 — generate ✅ for probability (session 1)
- [x] **Compute units → closed-form generators, with solvers proven against brute force.** `otk/core/types/math_bank_probability.py` adds 6 sets, one per gap:
  - `probability_union_m5`
  - `probability_two_way_table_m5`
  - `probability_without_replacement_m5`
  - `probability_digit_numbers_m5`
  - `probability_random_arrangement_m5`
  - `probability_grid_route_m5`

  Each is placed in `math_stages.py`. `test_math_bank_probability.py` enumerates every experiment by brute force over the generators' whole parameter range, and pins the source exams' printed answers. Distractors are named mistakes. The six probability sheets are now `generated`, and `plan` shows 0 of 15 units uncovered.
- [x] **เซต** (session 1). 13 units (`otk/knowledge/math/sets.json`) account for all 57 converted questions (32 distinct). `plan` found 9 gaps, and `otk/core/types/math_bank_sets.py` adds 8 sets to close them:
  - `set_expression_eval_m4`
  - `set_expression_match_m4`
  - `set_always_true_m4`
  - `set_two_set_word_m4`
  - `set_exactly_k_m4`
  - `set_region_algebra_m4`
  - `set_multiples_count_m4`
  - `set_extremal_m4`

  Each counting set draws hidden Venn-region counts and states totals derived from them. It answers with a solver that sees only the stated numbers, and `_agree` asserts that the solver recovers the hidden count on every item. `test_math_bank_sets.py` checks every solver against brute force over region counts, checks the "always true" verdicts on a larger universe, and pins 13 exam answers.
- [x] **ตรรกศาสตร์** (session 1). 9 units (`logic.json`) account for all 25 converted questions (17 distinct). There were 6 gaps, and `math_bank_logic.py` adds 6 sets:
  - `logic_compound_value_m4`
  - `logic_deduce_values_m4`
  - `logic_verbal_deduction_m4`
  - `logic_tautology_m4`
  - `logic_custom_connective_m4`
  - `logic_quantifier_finite_m4`

  They share one formula engine (build, TeX and Thai rendering, evaluate). Items are drawn only when the options split cleanly over every assignment the premises allow. `test_math_bank_logic.py` checks the engine against a compile-to-Python route, re-checks drawn items that way, and pins 6 exams' verdicts.
  - Digest issue seen: the `(onet)` logic file's items have no `ตอบ`; the solutions are unlabelled there. One O-NET item's stem swallowed the previous solution.
- [x] **3 จำนวนจริง** (session 1). The chapter spans six registry topics, so the units are split across six files: `polynomial-division`, `absolute-value`, `quadratic-inequality`, `quadratic-equation`, `real-numbers` and `linear` (all `.json`). 14 units cover all 115 converted questions (65 distinct). There were 7 gaps, and `math_bank_real.py` adds 7 sets, each filed with its own topic's stage path. How the answers are decided:
  - integer counts: exact scan;
  - absolute-value equations: exact piecewise solver;
  - coefficient problems: hidden-truth `_agree` check;
  - order properties: counterexample grid.

  `test_math_bank_real.py` re-solves every family with SymPy (installed, and `importorskip`-ed) and pins 11 exam answers.
  - **Placement rule learned:** a unit with no matching stage node (order properties at ม.4) goes to the node where the skill is taught (linear inequalities, ม.3). A new node would need three stages of sets.
- [x] **4 ฟังก์ชัน** (session 1). 12 units across 6 files: `functions`, `function-graphs`, `parabola`, `quadratic-range`, `derivative`, plus one source added to `quadratic-equation`. They cover all 95 converted questions (57 distinct).
  - Most units were already covered by existing sets (domain, composition, inverses, shifts, parabolas from features, modelling).
  - `math_bank_functions.py` adds 5 sets for the 5 gaps:
    - `piecewise_function_m4`
    - `graph_inequality_parameters_m4`
    - `relation_pairs_m4`
    - `graph_transform_point_m4` (reflections, and exponential-graph constants)
    - `derivative_chain_m5` (a chain-rule question found in this folder)
  - `test_math_bank_functions.py` checks against SymPy (piecewise solving, inequality solution sets, derivatives) and pins exam answers.
  - **Trap:** a draw loop whose condition can be unsatisfiable hangs the suite. `relation_pairs` drew a region with no lattice point. Every `while True` draw must be provably satisfiable; bound the parameters rather than hope.
- [x] **5 เลขยกกำลัง** (session 1). 8 units across `powers.json` and `exponential-equations.json`, plus 2 in `radicals.json`, cover all 77 converted questions (44 distinct). Many digests are garbled because equations are typeset as vector art, but the questions still classify. There were 5 gaps, and `math_bank_powers.py` adds 5 sets:
  - `exponential_equation_advanced_m4`: factoring, substitution, quadratic exponents, and inequalities
  - `rational_power_evaluate_m5`
  - `root_sign_properties_m5`
  - `power_compare_m5`
  - `radical_denest_m4`

  `test_math_bank_powers.py` checks with SymPy: real roots of negatives, solution sets, and denesting.
  - **Test note:** SymPy can return an endpoint as an unsimplified log expression. Compare `simplify(end - expected) == 0`, not the intervals directly.
- [x] **6 เอกซ์โพเนนเชียลและลอการิทึม** (session 1). 11 of the 42 questions were already claimed by chapter 5's exponential-equation units. `logarithms.json` adds 5 units for the rest (29 distinct questions). There were 3 gaps, and `math_bank_logs.py` adds 3 sets:
  - `log_mixed_bases_m5`
  - `log_equation_advanced_m5`
  - `log_inequality_m5`

  `test_math_bank_logs.py` checks the identities with SymPy, substitutes every solution back, and compares the inequality solvers with SymPy's solution sets. That check caught a solver bug on equal arguments.
- [x] **7 เรขาคณิตวิเคราะห์และภาคตัดกรวย** (session 1). 4 units in `conics.json`, `circles.json` and `lines.json` cover all 32 converted questions (16 distinct). The existing conic sets start from standard forms centred at the origin, but the exams start from general forms or from foci. `math_bank_conics.py` adds 4 sets:
  - `conic_general_form_m4`
  - `conic_focal_definition_m4`
  - `circle_tangency_m4`
  - `line_closest_point_m4`

  They are built backwards from Pythagorean triples and chosen tangency points. SymPy checks expand the standard forms, test the focal definitions at vertices, and verify distances; 6 exam answers are pinned.
- [x] **8 ตรีโกณมิติ** (session 1). 12 units in `trig-ratios.json`, `trig-functions.json`, `inverse-trig.json`, `trig-equations.json` and `triangle-laws.json` cover all 46 converted questions (32 distinct). The 8 `(rath)` trig files are still unconverted (interleaved labels, answers in a separate เฉลย file). There were 6 gaps, and `math_bank_trig.py` adds 6 sets:
  - `right_triangle_relations_m5`: hypotenuse plus one ratio or the area, linking the two acute angles
  - `trig_radian_arc_m5`: radians and arc length on a circle
  - `trig_identity_reduce_m5`: reduce to one function, cos⁴ − sin⁴, the sin 3θ/sin θ ratio
  - `inverse_trig_sum_m5`: sin/cos/tan of arcsin + arccos, A + B from tans, arcsin u + arccos v = π/2
  - `trig_equation_count_m5`: how many solutions in [0, nπ], including tan(λx) = tan(λπ) for irrational λ
  - `triangle_side_type_m5`: obtuse/right/acute from sides, and how many integer third sides give an obtuse triangle

  `test_math_bank_trig.py` checks identities with SymPy, counts roots by scanning, and brute-forces the triangle counts; 12 exam answers are pinned.
  - **Test note:** SymPy does not simplify sums like `atan(1/2) + atan(1/3) − π/4` or `tan(2·asin(5/13))` to 0. Compare at 50 digits (`abs(N(expr, 50)) < 1e-40`) instead.
- [x] **9 เมทริกซ์** (session 1). 5 units in `matrices.json` cover all 25 converted questions (13 distinct). The existing sets compute a determinant or an inverse; the exams reason about them. There were 3 gaps, and `math_bank_matrices.py` adds 3 sets:
  - `determinant_properties_m5`: row operations, det(kA), det(AB⁻¹), solving for an entry from det(B⁻¹A)
  - `matrix_unique_solution_m5`: the parameter value that makes det = 0
  - `matrix_equation_m5`: AX = C, ABᵗ = kI, [A : I] ~ [I : P], and a true-statement count for AB = I

  `test_math_bank_matrices.py` checks the exact `Fraction` arithmetic against SymPy matrices and the AB = I statements on random invertible pairs (each "false" one must fail somewhere); 6 exam answers are pinned.
- [x] **10 เวกเตอร์** (session 1). 5 units in `vectors.json` cover all 26 converted questions (15 distinct). There were 3 gaps, and `math_bank_vectors.py` adds 3 sets:
  - `vector_triple_product_m5`: (v × i) · (j + k), forms reducing to ±a · (b × c), u × v ⊥ w, which v is parallel
  - `vector_identity_m5`: |u · v|² + |u × v|² = |u|²|v|², cos θ from |u ± v|² = k|u × v|², a true-statement count
  - `vector_points_m5`: triangle area, AB ⊥ CD then |AD|, cos of an angle, all from 3-D points

  `test_math_bank_vectors.py` checks the triple-product forms symbolically and the statements on random vectors; 6 exam answers are pinned.
- [x] **11 จำนวนเชิงซ้อน** (session 1). 5 units in `complex.json` cover all 36 converted questions (18 distinct). There were 4 gaps, and `math_bank_complex.py` adds 4 sets:
  - `complex_power_cycle_m5`: iⁿ with large and factorial exponents, ((1 + i)/(1 − i))ⁿ, counting x with i^(px+q) = i^(rx+s)
  - `complex_equation_parts_m5`: z̄ + i|z| = a + bi, z + |z − s| = a + bi, square roots, |z² − m| = kiz + d
  - `complex_conjugate_root_m5`: building x² + ax + b and quartics/cubics from a complex root
  - `complex_modulus_rules_m5`: moduli of products and quotients, |z₁ − z₂| in polar form, a true-statement count

  `test_math_bank_complex.py` substitutes every solution back with SymPy (and shows rejected roots fail); 7 exam answers are pinned. A real bug surfaced: when x = ±y, the "swapped parts" distractor for a square root was itself a square root.
- [x] **12 หลักการนับ** (session 1). The probability chapter's `counting.json` and `permutation.json` gained 5 units and more sources; all 62 converted questions (31 distinct) are claimed. There were 4 gaps, and `math_bank_counting.py` adds 4 sets:
  - `counting_complement_m5`: "at least one" as total minus none
  - `coloring_regions_m5`: rows k(k − 1)ⁿ⁻¹, all-different colours, four-region layouts described in words
  - `arrangement_blocks_gaps_m5`: subjects kept together, alternating groups, no two neighbouring seats
  - `distribute_to_groups_m5`: labelled groups, two baskets with leftovers, n + 1 people into n rooms

  `test_math_bank_counting.py` recounts every closed form by brute-force enumeration; 13 exam answers are pinned.
- [x] **14 ลำดับและอนุกรม** (session 1). 12 units in `arithmetic-sequences.json`, `geometric-sequences.json`, `series.json` and `finance.json` cover all 188 converted questions (96 distinct). There were 5 gaps, and `math_bank_sequences.py` adds 5 sets:
  - `arithmetic_series_tricks_m6`: alternating sums, alternating squares, sums between two indices, products of cᵃⁿ
  - `sequence_patterns_m6`: second-difference sequences, aₙ from Sₙ, aₙ₊₂ − aₙ = d, Sₘ₋₁ from Sₘ and Sₘ₊₁, the triangle of numbers
  - `geometric_series_tricks_m6`: r from two conditions, a₁aₙ = aₖ², S₁₀ from S₁₂ with r = √q, sum vs alternating sum, Σaₙ² from Σaₙ and Σ(−1)ⁿaₙ, S∞ from S₅ and a₆ + ⋯ + a₁₅
  - `telescoping_series_m6`: Σ c/((n + p)(n + p + k)), the Fibonacci-like sum, mean from the median of 1/(n(n + 1)), Σ k·2ᵏ
  - `compounding_periods_m5`: rate per period and number of periods, forward and backward, interest earned

  `test_math_bank_sequences.py` recomputes every answer term by term or with SymPy's summation; 16 exam answers are pinned.
- Fix found by `test_core`'s invariants (more seeds than the per-set tests): `vector_points_m5` crashed when a distractor's vector had length 0. `length_tex(0)` now returns 0, and D = A is redrawn.
- **Test-run note:** don't wire new modules or edit knowledge JSON while the repo-wide suite runs. `test_committed_knowledge_is_valid` reads the JSON at test time but the registry at import time, so it reports a spurious failure.
- [x] **15 แคลคูลัส** (session 1). 7 new units, spread over the new `calculus-*.json` files plus one new unit in `derivative.json`, cover all 51 converted questions (28 distinct). There were 4 gaps, and `math_bank_calculus.py` adds 4 sets:
  - `parabola_area_m6`: the parabola from the area it encloses with the x-axis
  - `cubic_critical_points_m6`: build a cubic from its critical points; statements about increase and decrease
  - `tangent_conditions_m6`: a tangent with a given slope; the quadratic from its minimum and a tangent line; tangents to k/(x + d)
  - `derivative_inverse_product_m6`: g′(b) for g = f⁻¹; ∫(2x f + (x² − c) f′); the chain rule from values

  SymPy checks everything, including g′ by implicit differentiation; 9 exam answers are pinned.
- [x] **16 สถิติ** (session 1). 6 units in `stats-central.json`, `stats-position.json`, `stats-spread.json` and `stats-presentation.json` cover all 111 converted questions (105 distinct). The existing sets already covered most of them; the classification was scripted, with every tag resolved and checked against the digest. There were 2 gaps, and `math_bank_stats.py` adds 2 sets:
  - `stats_data_conditions_m6`: mean = mode; median − mode = k; data from mode, median and range. Hidden data are recovered by brute force, and a draw is kept only when the asked quantity is unique.
  - `stats_transform_m6`: y = ax + b; variance from Σ(x − c)²; x̄ ± ks; pooled variance; min Σw|a − x|

  `test_math_bank_stats.py` rechecks with the `statistics` module and brute force.
- [x] **17 ตัวแปรสุ่ม** (session 1). 3 units in `random-variables.json` cover all 24 converted questions (12 distinct). There were 2 gaps, and `math_bank_random.py` adds 2 sets:
  - `normal_z_table_m6`: the stem prints the z-table, rounded to 4 places; the questions ask for areas, percentile cut-offs, equal standard scores, or μ and σ from symmetric tails
  - `expected_game_value_m6`: expected profit of a two-ticket draw
- **All 17 rathcenter math chapters are through Phases 3–5.** Every converted rathcenter question is claimed by a knowledge unit, and `plan` reports no uncovered units (140 units).
- [x] **3 จำนวนจริง, (สสวท) transcripts** (session 2). The 286 transcribed questions are claimed by sections; four new units (`poly.division-algorithm`, `real.partial-fractions`, `abs.properties`, `abs.inequality`). Three gaps, and `math_bank_textbook_real.py` adds 3 sets:
  - `polynomial_long_division_m4`: quotient or remainder on division by a monic quadratic, or the dividend from b, q, r. The distractors are real divisions after a slip (missing terms dropped, divisor signs flipped, divisor constant forgotten).
  - `partial_fractions_m4`: A, B for two linear factors (the cover-up rule), or A + B + C over x(x² + k)
  - `absolute_value_properties_m4`: which statement always holds, decided by counterexample search
  `test_math_bank_textbook_real.py` re-solves with SymPy.
- [x] **1, 2, 4, 6, 7 (สสวท) transcripts** (session 2). 1,178 questions claimed by sections (one exercise number at a time in the mixed chapter-end sets). Two new units, `logic.propositions` and `function.monotonic` (the latter already covered by `increasing_interval` and `monotonic_at_point`). One gap: `math_bank_textbook_logic.py` adds `proposition_identify_m4` (proposition, open sentence, or neither; and truth value), whose mathematical labels the test evaluates.
- Hints: main now requires a strategy hint for every Foundation and Fluency IPST maths set (`test_math_hints.py`, which belongs in the suite command below). 31 sets this branch had wired in early lacked one; `math_hints.py` now has them. Any new set placed in stage 1 or 2 needs a hint there too.
- [ ] Next: transcribe the other (สสวท) chapters the same way, one chapter at a time, then their knowledge pass. After that, Phase 5 concept fact-banks and Phase 6 automation.
- Generator conventions learned so far:
  - Foundation-stage sets offer 3 choices (`max_choices`); test against that, not 4.
  - Never put Thai in TeX, not even in `\text{}`. Split into text and math blocks.
  - Put a space between a Latin letter and a Thai word (`โรงพยาบาล A และ`).
  - Don't nest same-type quotes in f-strings; the repo also runs Python 3.10/3.11.
  - Check every "named mistake" distractor really differs from the answer. Some are equal by identity, e.g. 2/C(a+b, a) = 2·a!·b!/(a+b)!.
- [ ] Concept units → declarative fact-bank format (from `openthaiknowledge-bank/fact_data/*.py` dicts) + generic types (which-belongs, odd-one-out, match, classify). This waits until a topic has concept units without a set.

### Phase 6 — automation
- [ ] Extend the skill to the notes path; headless per-sheet runner

## 4. Bank at a glance

_From `sheetpipe bank status`, 2026-10-02, after the root was tidied._
`openthaiknowledge-bank/README.md` explains every folder and the `rathcenter` file
prefixes.

```
folder      files  exam  notes  data  new  generated  green  ignored
Faii            1     1                         1
fact_data       4                  4    4
misc            1                                              1
notes          10           10         10
outputs         9     3      6                                 9
rathcenter    305   305               51      253              1
specs           1            1                  1
สอวน_math       7     7                 1                 6
TOTAL         338   316     17     4   66      255      6     11
```

- **rathcenter: 5,360 questions converted and claimed.** What remains: about
  50 `(สสวท)` files of chapters 11–17 (hand transcription, chapter 11 in
  progress) and 3 stray `(1)` files.
- **no-text**: `physics/level/unspecified-level/Faii/ข้อสอบแรง.pdf` (hand-digested) and
  `mathematics/level/upper-secondary/posn-math/posn1-64-math.pdf` (27/30 solvers verified).
- **notes/topics/** (6 topic notes, formerly `new_sheet/`) are not yet
  digested. `กระบวนการเปลี่ยนแปลงของหิน` has no matching types at all; the
  others are partly covered.
- **outputs/** (`teaching_plan/`, `review_sheet/`) is marked `ignored`: these
  are written *from* existing sets, not sources.
- The root copy of the 2568 สอวน. paper was a byte-identical duplicate and was
  removed; `posn2568_math` now points at `mathematics/level/upper-secondary/posn-math/01-วิชาคณิตศาสตร์.pdf`.

## 5. Traps already found

- **PDFs are in Google Drive and Git LFS, and fetched on demand.** Since
  2026-12-25 `bank fetch` and `bank evict` use the Drive copy first; see
  [SHEET_BANK_STORAGE.md](SHEET_BANK_STORAGE.md). About the LFS copy:
  - The LFS objects are stored with the openthaiknowledge-bank repository
    itself (until 2026-10-16 they were stored with TutorRank's). The bank's
    `.lfsconfig` excludes every PDF from automatic fetches, to stay inside
    GitHub's LFS download quota. The bank's PDFs total 13.86 GB.
  - A clone therefore holds pointer files for the PDFs. `bank scan` skips them
    as absent, and `convert` says what to fetch.
  - Fetch only what a stage needs: `python -m otk.tools.sheetpipe bank fetch
    "mathematics/level/upper-secondary/rathcenter/13-*"`. For files not in Drive that wraps `git lfs pull --include … --exclude ""`.
  - The pipeline mostly works from the committed digests, so most sessions
    fetch nothing.
  - The bank did outgrow the LFS budget (2026-12-25); Google Drive took over
    instead of the Cloudflare R2 server proposed in session 1.
  - The default bank root (`openthaiknowledge-bank/` of the checkout you run in) is
    enough; no `--root` is needed.
- **rathcenter question numbers are margin labels.** Each is its own narrow
  block at x≈72, level with the question's first line, but the text layer
  emits the labels at the *end* of the page. Text order inside a question is
  not reading order either (set definitions come after the tag). Cut by
  geometry; `choiceblock.py` does.
- **Solutions runs drop labels sometimes**, and some files have no solution
  labels at all. Anchor on the source tag, which every solution repeats.
- **Stacked math in choices.** `1.` alone on a line, then `1` / `5` = 1/5.
  The JSON keeps the lines; the Markdown shows `1/5`.
- **สอวน. equations are vector art.** Text extraction drops exponents and
  variables (see `openthaiknowledge-bank/mathematics/level/upper-secondary/posn-math/HANDOFF.md`). Transcribe from page
  renders.
- **Glyph damage is per document, not per font name.** Each PDF embeds its
  own Cordia New subset with its own broken ToUnicode map. Only `Cordia New` /
  `CordiaNew` spans are damaged; THSarabun and Angsana are clean.
  - The same ASCII letter differs between PDFs: `U` is `้` in most and was
    once scored as `่`.
  - Dictionary membership is not enough: `ครั่ง`, `ทั่ง` and `นั่น` are real
    words. Score with word frequency, which `fontfix` does.
  - Digits next to Thai are often maths (`น3`, `น2ล` → `นิล`!). A digit needs
    two distinct improving words before it is mapped.
  - `ตอบ`-style Thai+digit hits like `คณิต1` are not damage.
- **Answer-key files live in the bank.** For example
  `mathematics/level/upper-secondary/rathcenter/8-trigonometry/(rath) เฉลย.pdf`. Stage 2 should pair them with
  their question file rather than treat them as sheets.
- **`new_sheet/`, `review_sheet/`, `teaching_plan/` moved into the bank.**
  The user decided this in session 1. The tracked `.md` files moved with
  `git mv`, and references were updated.
- **Merging this branch into the main checkout.** The main checkout still has
  the bank PDFs as *untracked* files at the same paths that the branch now
  tracks, so `git merge` stops with "untracked working tree files would be
  overwritten". They are byte-identical to the committed ones (the bank
  hashes match). **Before merging**, move them aside, for example
  `mv openthaiknowledge-bank ../openthaiknowledge-bank.bak`, then after the merge run
  `git lfs pull`. Also delete the stale `teaching_plan/`, `new_sheet/` and
  `review_sheet/` folders at the repo root, which only hold untracked PDFs by
  then. The `.zip` in the bank stays ignored.
- **OCR quality.** Thai prose is good with `--psm 6`, but expect `ข้าย` for
  ซ้าย and `A.` for `ง.`. Maths comes out garbled. It takes ~4 s per page at
  300 dpi.
- **OCR setup.** Tesseract is from `winget install UB-Mannheim.TesseractOCR`
  and ships English only. Thai lives in `%LOCALAPPDATA%\tessdata`
  (tessdata_best `tha`, `eng`, and `osd` copied from the install), because
  Program Files needs admin. `ocr.py` finds both automatically.
- **Faii's paper restarts numbering in each of its five parts** and has answer
  keys inline, so `split_items` reads only one run. The sectioned splitter
  (Phase 2) fixes that.
- **`(สสวท)` answer pages use Latin-1 letters for consonants** (`üิชา` =
  วิชา, `ý` = ศ, `ÿ` = ส, `þ` = ษ, `Ā` = ห), as well as PUA vowels (`` =
  ี, `` = ึ). `thai.normalize` handles the PUA; the consonants are
  still open.
- **PyThaiNLP** (`pip install pythainlp`, already in `pyproject.toml`'s
  optional dependencies) is needed for the font repair. Without it, extraction
  falls back to the table repair.
- **Windows console is cp1252.** Any script printing Thai must reconfigure
  stdout to UTF-8 (the CLI's `main` does) or set `PYTHONIOENCODING=utf-8`.

## 6. Session log

### 2026-12-25 — สมาคมคณิตฯ ม.ปลาย (Rathcenter), wave 9: พ.ย. 2554 to 2562 and 2566 to 2568

- **Scope.** The November papers `3780-2554`, `3783-2555`, `3781-2556`, `3782-2557`, `3791-2558`, `3788-2559`, `3787-2560`, `3790-2561` (35 items each: 1–15 with four choices, 16–35 without), `3789-2562`, `3785-2566`, `3784-2567` (25 each) and `3786-2568` (26), the last four without choices, in `mathematics/level/upper-secondary`. The key follows the last question page of each paper.
- **Transcription.** One `sheet-transcriber` per paper. The key page and two question pages of each paper were compared with the page images by eye, and every transcript was read through. The worked ideas (แนวคิด) are not transcribed. Faulty keys and items are listed with the green papers.
- **Claims.** `docs/for_admin/sheet_digestion_samakhom_wave9.py` (re-runnable): 381/381 claimed, no new units and no new sets.
- **Green.** All twelve papers, 381/381 solvers; see the green-paper list later in this log.
- **Next.** The PAT 1, A-NET and สมาคมคณิตฯ ม.ปลาย papers of this group are all done.

### 2026-12-25 — A-NET (Rathcenter), wave 8: ก.พ. 2549, มี.ค. 2550, มี.ค. 2551 and มี.ค. 2552

- **Scope.** `15358-A-NET-2549`, `15357-A-NET-2550`, `15356-A-NET-2551` and `15355-A-NET-2552` in `mathematics/level/unspecified-level`: 35 items each, 25 with four choices and 10 numeric ones printed as 1–10 again, numbered 26–35 in the transcripts and the tags; keys on pages 13, 14, 15 and 13.
- **Transcription.** One `sheet-transcriber` per paper. The printed keys match on all 140 items; two pages of each paper were compared with the page images by eye. There are no worked solutions.
- **Claims.** `docs/for_admin/sheet_digestion_anet_wave8.py` (re-runnable): 140/140 claimed, no new units and no new sets.
- **Green.** All four papers, 140/140 solvers; see the green-paper list later in this log.
- **Next.** 12 สมาคมคณิตฯ ม.ปลาย papers remain at "new" from this group.

### 2026-12-25 — PAT 1 (Rathcenter), wave 7: มี.ค. 2552, ก.ค. 2552 and ต.ค. 2552

- **Scope.** `71-PAT1-…-52` (March 2552), `72-PAT1-…-52` (July 2552) and `73-PAT1-…-52` (October 2552): 50 items each; keys on pages 19, 18 and 19. March and July have four choices throughout. October has 25 items with choices and 25 numeric ones printed as 1–25 again, numbered 26–50 in the transcript and the tags.
- **Transcription.** One `sheet-transcriber` per paper. The printed keys of March and July match by script and October's by eye (three keys are in brackets and one is "-"); two pages of each paper were compared with the page images by eye. There are no worked solutions.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave7.py` (re-runnable): 150/150 claimed, no new units and no new sets.
- **Green.** All three papers, 150/150 solvers; see the green-paper list later in this log.
- **Next.** The PAT1 papers in this folder are done. 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new".

### 2026-12-25 — PAT 1 (Rathcenter), wave 6: มี.ค. 2553, ก.ค. 2553, ต.ค. 2553 and มี.ค. 2554

- **Scope.** `74-PAT1-…-53` (March 2553), `75-PAT1-…-53` (July 2553), `76-PAT1-…-53` (October 2553) and `77-PAT1-…-54` (March 2554): 50 items each, 1–25 with four choices, 26–50 numeric; keys on pages 18, 18, 19 and 19.
- **Transcription.** One `sheet-transcriber` per paper. The printed keys match by script (มี.ค. 2554 item 49 has none); two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave6.py` (re-runnable): 200/200 claimed, no new units.
- **Sets.** The new `math.power_equals_one_m4` (after ต.ค. 2553 item 29) covers `math.entrance.power-equals-one-cases`; the existing `math.latin_missing_sum_p1` now covers `math.entrance.latin-square-fill`. Drawn answers are re-derived with exact powers in `test_math_bank_pat1.py`.
- **Green.** All four papers, 200/200 solvers; see the green-paper list later in this log.
- **Next.** 3 PAT1 papers (2552), 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new".

### 2026-12-25 — PAT 1 (Rathcenter), wave 5: ธ.ค. 2554, มี.ค. 2555 and ต.ค. 2555

- **Scope.** `78-PAT1-…-54` (December 2554), `79-PAT1-…-55` (March 2555) and `80-PAT1-…-55` (October 2555): 50 items each, 1–25 with four choices, 26–50 numeric; keys on pages 18, 18 and 19.
- **Transcription.** One `sheet-transcriber` per paper. The printed keys match by script except the two faulty items below; two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave5.py` (re-runnable): 150/150 claimed, no new units.
- **New sets.** `math.integer_triples_count_m4` (after ธ.ค. 2554 item 24 and มี.ค. 2555 item 41) covers `math.entrance.triple-count-constraint`; `math.remainder_conditions_m1` (after มี.ค. 2555 item 47) covers `math.entrance.remainder-conditions`. Drawn answers are re-derived by trying every whole number in `test_math_bank_pat1.py`.
- **Green.** All three papers, 150/150 solvers; see the green-paper list later in this log.
- **Next.** 7 PAT1 papers (2552 to 2554), 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new".

### 2026-12-25 — PAT 1 (Rathcenter), wave 4: มี.ค. 2556, มี.ค. 2557 and เม.ย. 2557

- **Scope.** `81-PAT1-…-56` (March 2556: 50 items, 1–25 with four choices, 26–50 numeric; key on page 20), `82-PAT1-…-57` (March 2557) and `83-PAT1-…-57` (April 2557): 45 items each, 1–30 with four choices; keys on pages 17 and 19.
- **Transcription.** One `sheet-transcriber` per paper. All printed keys match by script; two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave4.py` (re-runnable): 140/140 claimed, no new units.
- **New sets.** `math.compare_roots_m5` (after มี.ค. 2556 item 25) covers `math.entrance.compare-roots-by-powers`; `math.sin_cos_product_m5` (after มี.ค. 2556 item 28) covers `math.entrance.trig-sum-to-product`. Drawn answers are re-derived in floating point from the printed stems in `test_math_bank_pat1.py`.
- **Green.** All three papers, 140/140 solvers; see the green-paper list later in this log.
- **Next.** 10 PAT1 papers (2552 to 2555), 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new".

### 2026-12-25 — PAT 1 (Rathcenter), wave 3: พ.ย. 2557, มี.ค. 2558 and ต.ค. 2558

- **Scope.** Three papers of 45 items: `84-PAT1-…-57` (November 2557), `85-PAT1-…-58` (March 2558), `86-PAT1-…-58` (October 2558). The first two have four choices per item, the third five. The November 2557 key is on page 19, the others on page 17.
- **Transcription.** One `sheet-transcriber` per paper. The printed keys match by script (ต.ค. 2558 item 37 has none); two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave3.py` (re-runnable): 135/135 claimed, no new units.
- **New sets.** `math.digit_condition_numbers_m4` (after ต.ค. 2558 item 38) covers `math.entrance.digit-condition-casework`; `math.squares_sum_zero_m4` (after มี.ค. 2558 item 30) covers `math.entrance.sum-of-squares-zero`. Drawn answers are re-derived by listing in `test_math_bank_pat1.py`.
- **Green.** All three papers, 135/135 solvers; see the green-paper list later in this log.
- **Tooling note.** `sheetpipe convert` rewrites `bank.json`, so run it for one paper at a time: in parallel, the last one to finish drops the others' records.
- **Next.** 13 PAT1 papers (2552 to April 2557), 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new".

### 2026-12-25 — PAT 1 (Rathcenter), wave 2: มี.ค. 2559, ต.ค. 2559 and มี.ค. 2560

- **Scope.** Three papers of 45 items: `87-PAT1-…-59` (March 2559), `88-PAT1-…-59` (October 2559), `89-PAT1-…-60` (March 2560). Same layout and printed key as wave 1.
- **Transcription.** One `sheet-transcriber` per paper. All 135 answers match the printed keys by script; two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave2.py` (re-runnable): 135/135 claimed, no new units. It uses `apply()` from the wave 1 script.
- **New set.** `math.adjacent_colour_rows_m4` (rows with no two neighbouring colours alike, after มี.ค. 2560 item 32) covers `math.entrance.adjacent-colour-sequences`; answers re-derived by listing rows in `test_math_bank_pat1.py`.
- **Green.** All three papers, 135/135 solvers; see the green-paper list later in this log.
- **Disk.** `bank evict` stopped without deleting anything: GitHub reports the bank repository over its LFS budget. The six PAT1 PDFs of waves 1 and 2 are still on disk.
- **Next.** 16 PAT1 papers (2552–2558), 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET remain at "new". The 2552–2558 sittings have tagged twins in the chapter worksheets.

### 2026-12-25 — PAT 1 (Rathcenter), wave 1: ก.พ. 2561, 2562 and 2563

- **Scope.** The three newest of the 22 PAT1 papers: `90-PAT1-…-61`, `91-PAT1-…-62`, `92-PAT1-…-63`. Each has 45 items: 1–30 with five choices, 31–45 fill-in numbers. Each has a printed key.
- **Transcription.** One `sheet-transcriber` per paper. All 135 answers match the printed keys by script; two pages of each paper were compared with the page images by eye. The worked solutions were not checked.
- **Parser fix.** `TAG` in `sheetpipe/transcript.py` no longer lets a tag contain `[`. 2563 item 17 has `[0, ∞)` in its stem and lost its tag; no other transcript parses differently.
- **Claims.** `docs/for_admin/sheet_digestion_pat1_wave1.py` (re-runnable): 135/135 claimed.
- **New units.** `math.logic.quantifier-real`, `math.line.linear-programming`, `math.matrix.adjugate`, `math.stats.regression-line`.
- **New sets.** `math.linear_programming_m4`, `math.linear_solution_count_m4` (covers `math.entrance.linear-diophantine-count`) and `math.adjugate_m5`; answers re-derived in `test_math_bank_pat1.py`.
- **Green.** All three papers, 135/135 solvers; see the green-paper list later in this log.
- **Next.** 19 PAT1, 12 สมาคมคณิตฯ ม.ปลาย and 4 A-NET papers remain at "new". Older PAT1 sittings have tagged twins in the chapter worksheets, so many claims should come from those.

### 2026-12-11 — วิชาสามัญ คณิตศาสตร์ 1 (Rathcenter), wave 3: ม.ค. 2558, 2557, 2556 and 2555

- **Scope.** Four Math 1 papers, 20005–20008, one per January sitting. Items 1–10 are fill-in numbers with no choices; items 11–30 have five choices. Each paper has a printed key and worked solutions.
- **Transcription.** One `sheet-transcriber` per paper. All 120 answers match the printed keys: the 80 choice keys were checked mechanically and the 40 fill-in numbers by eye against the key pages. One page of each paper was spot-checked, along with every item a transcriber flagged (2556 items 13 and 27, 2555 items 14 and 27).
- **Claims.** `docs/for_admin/sheet_digestion_wichasaman_wave3.py` (re-runnable): 120/120 claimed. The chapter worksheets have no January twins, so every item is mapped by hand. All 61 units used already have sets; no new units or sets.
- **Green.** All four papers went green the same day (120/120 solvers); see the green-paper list later in this log.
- **Next.** The 14 วิชาสามัญ papers are done. The other 38 Rathcenter-published papers (PAT1, สมาคมคณิตฯ ม.ปลาย, A-NET) remain at "new".

### 2026-12-11 — วิชาสามัญ คณิตศาสตร์ 1/2 (Rathcenter), wave 2: มี.ค. 2561, ธ.ค. 2559 and ธ.ค. 2558

- **Scope.** Six papers, 19999–20004: Math 1 and Math 2 of each sitting, 30 five-choice items each, with a printed key and worked solutions.
- **Transcription.** One `sheet-transcriber` per paper; all 180 answers match the printed keys (checked mechanically against each key page). Spot-checked page renders of every paper. The transcriber again wrongly reported that a text layer (20001's, from page 4) belonged to another paper; its header comment was corrected.
- **Claims.** `docs/for_admin/sheet_digestion_wichasaman_wave2.py` (re-runnable): 180/180 claimed, 151 through their `กสพท` worksheet twins and 29 mapped by hand. 2561/1 item 24 (median from a frequency table) was first mapped to a unit with no set and moved to `math.stats.central`. No new units; `math.entrance.divisor-count-formula` is now covered by `math.count_divisors`.
- **New set.** `math.divisor_quotient_p6` (ป.6 ห.ร.ม. และ ค.ร.น., stage 3) asks for the m with n/(n − m) a whole number (their count or sum), after 2559/1 item 28. It covers `math.entrance.divisor-condition-sum`. Answers are re-derived in `test_math_bank_wichasaman.py`, and the exam's 2¹⁰⁰ case is checked with SymPy. Registry pin 6165 → 6166.
- **Green.** The same day all six went green (180/180 solvers, each with an independent check); see the green-paper list later in this log.
- **Next.** Wave 3: the January 2555–2558 Math 1 papers (20005–20008), which have no twins.

### 2026-12-11 — วิชาสามัญ คณิตศาสตร์ 1/2 (Rathcenter), wave 1: มี.ค. 2562 and มี.ค. 2563

- **Scope.** 52 Rathcenter-published exam papers sit outside the `rathcenter/` folder, downloaded through Roonpii, all at "new": วิชาสามัญ คณิตศาสตร์ 1 (9) and 2 (5), PAT1 (22), สมาคมคณิตฯ ม.ปลาย (12) and A-NET (4). The 14 วิชาสามัญ papers (`mathematics/level/upper-secondary/*-PDF-30-Rathcenter.pdf`) come first. Wave 1 is the four March 2562 and 2563 papers (19995–19998), 30 five-choice items each, with a printed key and worked solutions.
- **Transcription.** One `sheet-transcriber` per paper. The text layer is usable but splits stacked fractions and exponents, so every item was read against the renders. Spot-checked pages 1 and 6 of 19996, pages 3 and 8 of 19998, page 3 of 19995 and page 7 of 19997. All 120 answers were recomputed and match the printed keys (checked mechanically against each key page). No key errors. One transcriber wrongly reported that 19997's text layer belonged to another paper; its header comment was corrected.
- **Duplicates.** The Rathcenter chapter worksheets already carry most of these questions, tagged by the exam's older name `กสพท คณิตk (มี.ค. 25yy/n)`: 102 of the 120. Each is claimed by the units that claim its twin. Every twin was compared by stem; the low-similarity pairs differ only in the old digests' scrambled text layer. The worksheets also carry ธ.ค. 2558, ธ.ค. 2559 and มี.ค. 2561 twins, so wave 2 can reuse the same mechanism.
- **Claims.** `docs/for_admin/sheet_digestion_wichasaman_wave1.py` (re-runnable): 120/120 claimed; 18 without a twin are mapped by hand. It writes each knowledge file back in its own layout (indent 1, indent 2, or hand-compacted with the tag spliced in), so the diff is claims only. Two new ม.4 units in `real-numbers.json`: `math.real.gcd-lcm-product` (covered by `math.gcd_lcm_relation_p6`) and `math.real.gcd-lcm-pair-recovery`.
- **New sets.** Both are stage 3, with answers re-derived in `test_math_bank_wichasaman.py`:
  - `math.gcd_lcm_pair_p6` (ป.6 ห.ร.ม. และ ค.ร.น.) recovers a pair from its HCF and LCM plus a digit condition, or finds the LCM from ab and LCM − HCF (2563/1 items 2 and 13). Checked by brute force over every pair.
  - `math.magic_square_m1` (ม.1 จำนวนเต็ม) finds the centre or the line sum of a 3 × 3 magic square of integers or fractions (2563/2 item 18). It also covers `math.entrance.magic-square` (6 questions) and `math.primary5.magic-square-centre`. Checked by solving the line-sum system in SymPy.
- **Status.** The four papers reach "generated". Registry pin 6163 → 6165.
- **Validation.** The targeted batch passes (27,937 passed, 1 skipped) and Ruff passes.
- **Green.** The same day all four went green (120/120 solvers, each with an independent check); see the green-paper list later in this log.
- **Next.** Wave 2: ธ.ค. 2558 and ธ.ค. 2559 (1 and 2) and มี.ค. 2561 (1 and 2), then the January 2555–2558 Math 1 papers, which have no twins.

### 2026-12-03 — Four Salesian 2563 papers (ป.3–ป.6), a partial-fill set

- Transcribed and digested four papers, 20 items each:
  - `mathematics/level/primary-3/4322-3-2563-2-2.pdf`: money with a decimal point, patterns, two-step sentences.
  - `mathematics/level/primary-4/4510-4-2563-1-2.pdf`: sentences for large-number stories, multiplicative patterns, reflex angles.
  - `mathematics/level/primary-5/4688-5-2563-2-3.pdf`: box volume and capacity.
  - `mathematics/level/primary-6/4870-6-2563-2-3.pdf`: triangle, quadrilateral and circle stories.
- **Answers.** All 80 were recomputed and agree with the printed keys.
  - In 4510 item 17, the stem prints a third blank that no choice fills.
  - 4870 item 10 (a dormitory with a corridor) only works when the corridor runs the full length of the building.
- **Sets.** One new set, `partial_fill_litres_p5` (ป.5 ปริมาตร). It asks for the litres in a box filled to a given depth or half full.
- **Claims.** `docs/for_admin/sheet_digestion_salesian_2563_third.py` claims all 80 items. All four papers reach generated.
- **Validation.** The targeted batch passed (36,052 passed, 15 skipped) and Ruff passes. The catalog now has 6,092 sets.

### 2026-12-03 — Four more Salesian 2/2563 papers (ป.2, ป.4, ป.5, ป.6), two sets

- Transcribed and digested four papers, 89 items in all:
  - `mathematics/level/primary-2/4139-2-2563-2-3.pdf`: 20 items, plus a pictograph with five parts (21–25).
  - `mathematics/level/primary-4/4503-4-2563-2-3.pdf`: 20 items and fill-ins 21–22.
  - `mathematics/level/primary-5/4685-5-2563-2-3.pdf`: 20 items and fill-ins 21–22.
  - `mathematics/level/primary-6/4871-6-2563-2-2.pdf`: concept midterm, 20 items.
- **Printed keys.** Every answer was recomputed. Two keys are wrong:
  - **4503 item 21.** The worked solution multiplies 2 h 15 min by 7 as if it were the decimal 2.15. That gives 15 h 05 min; the right answer is 15 h 45 min. The transcript gives 15 h 45 min.
  - **4871 item 4.** The key, ค, says an acute triangle is equilateral, which is false. ก and ข are both defensible. The transcript gives ก with a comment; the maintainer should decide.
- **Sets.** Two new sets:
  - `repeated_duration_p4` (ป.4 เวลา) multiplies an hours-and-minutes or a months-and-days duration and regroups. Its distractors include the paper's own decimal slip.
  - `pattern_kind_choice_p3` (ป.3 แบบรูป) asks which pattern repeats, or which pattern's relation differs from the others. It covers 4321 items 5–6, so 4321 now reaches generated.
- **Claims.** `docs/for_admin/sheet_digestion_salesian_2563_more.py` claims all 89 items. It creates four ป.6 knowledge files: triangles, triangle area, circles, and polygons (flagged `new_topic`, since ป.6 has no registry topic for it).
- **Status.**
  - 4139, 4503 and 4685 reach generated.
  - 4871 stays extracted. Its polygon units have no set yet: reshaping wire, regular-polygon perimeter and polygon angle parts. Neither does circle radius scaling.
- **Validation.** The targeted batch passed (41,207 passed, 15 skipped) and Ruff passes. The catalog now has 6,091 sets.

### 2026-12-03 — Four Salesian 2/2563 finals (ป.3, ป.5, ป.6), four sets

- Transcribed and digested four finals, 85 items in all:
  - `mathematics/level/primary-3/4321-3-2563-2-3.pdf`: 20 items and fill-ins 21–23.
  - `mathematics/level/primary-5/4686-5-2563-2-2.pdf`: 20 items.
  - `mathematics/level/primary-6/4867-6-2563-2-3.pdf`: 20 items and fill-ins 21–22.
  - `mathematics/level/primary-6/4868-6-2563-2-2.pdf`: 20 items.

  Every answer was recomputed and agrees with the printed keys. Two
  oddities, both kept as printed:
  - The 4867 item 18 pie chart adds up to 105%.
  - 4321 item 23 shares 3,400 baht among 3 and prints 1,133.33.
- **Sets.** Four new sets:
  - `repeating_nth_term_p3` (ป.3 แบบรูป)
  - `ratio_from_difference_p6` (ป.6 อัตราส่วนและมาตราส่วน)
  - `resale_chain_price_p6` and `interest_for_days_p6` (ป.6 ร้อยละ)

  `test_math_bank_salesian_2563_ratio.py` checks each by an independent
  route.
- **Claims.** `docs/for_admin/sheet_digestion_salesian_2563_four.py` claims
  all 85 items. 4686, 4867 and 4868 reach generated. 4321 stays extracted:
  its unit `pattern-kind-judgement` (telling a repeating pattern from a
  constant-step one, items 5–6) has no set yet.
- **Validation.** The targeted batch passed (38,472 passed, 15 skipped) and
  Ruff passes. The catalog now has 6,089 sets.

### 2026-12-03 — ASMOPSS 2022 ป.1 and ป.5 selection papers, four puzzle sets

- Transcribed two ASMOPSS Thailand 2022 national selection papers, 30
  multiple-choice items each:
  - `mathematics/level/primary-1/3538-ASMOPSS-2565-.1.pdf`
  - `mathematics/level/primary-5/3434-ASMOPSS-2565-.5.pdf`

  Both have a printed key, and all 60 answers were recomputed. Some items
  rest on the figures, so their answers follow the key:
  - ป.1: the hidden cube in item 9, the tangram in item 23 and the bricks in
    item 24.
  - ป.5: the figure sequence in item 12.
  - ป.5 item 20 assumes posts 0.7 m apart, which is the only spacing that
    gives the key.
- **Sets.** Four new sets:
  - `related_amounts_total_p1`, `digit_sum_count_p1` and
    `double_plus_equation_p1`, in ป.1 โจทย์ปัญหา.
  - `bounce_distance_p5`, in ป.5 โจทย์ปัญหาเศษส่วน.

  `test_math_bank_asmopss_2565.py` checks them by brute force and by
  simulating the bounce.
- **Claims.** `docs/for_admin/sheet_digestion_asmopss_2565.py` claims all 60
  items. Puzzle units with no IPST ป.5 home are in
  `primary5-problem-solving.json`, marked `new_topic`.
- **Status.** Both papers stay at extracted. Many competition units have no
  set yet. In ป.1 these are figure counting, tangram, stacking and parity. In
  ป.5 they are cryptarithms, the snail, the letter cycle, pair averages, the
  magic square and the digit deduction. Those units are where to add sets
  later.
- **Validation.** The targeted batch passed (35,502 passed, 15 skipped) and
  Ruff passes. The catalog now has 6,085 sets.

### 2026-12-03 — Four Salesian concept papers, a train-timetable set

- Word-problem papers had stopped adding sets, so I moved on to the ฉบับที่ 2
  ความเข้าใจ (concept) papers. All four are finals with 20 multiple-choice
  items each:
  - `mathematics/level/primary-1/3988-1-2563-1-2.pdf` (1/2563)
  - `mathematics/level/primary-1/3991-1-2563-1-2.pdf` (1/2563)
  - `mathematics/level/primary-4/4504-4-2563-2-2.pdf` (2/2563)
  - `mathematics/level/primary-4/4507-4-2563-2-2.pdf` (2/2563)

  The transcripts describe the pictures in brackets: counted birds, ordinal
  rows, shapes, and a Bangkok–Hat Yai timetable. All 80 answers were
  recomputed and agree with the printed keys.
- **Sets.** The only gap is the timetable (4504 items 7–10). The new set is
  `train_timetable_p4`, placed in `math_stages.py`.
  - It builds a four-train, five-station table with one station where only
    one train stops.
  - It asks for one of three things: a train's time at a station (the
    distractors are row and column slips), which train stops there, or which
    train arrives first.
  - `test_math_bank_primary4_timetable.py` parses the printed table back
    into a grid and answers from it.
- **Claims.** `docs/for_admin/sheet_digestion_concepts14_four.py` claims all
  80 items exactly once, adding fourteen units. Knowledge validation: 2,170
  units, zero problems. All four papers reach generated.
- ป.4 rises from 164 to 165 sets.
- **Validation.** The targeted batch passed (34,275 passed, 15 skipped, plus
  the 302 timetable checks), and all earlier golden draws are unchanged. Ruff
  passes.

### 2026-12-03 — Four Primary 1 and 5 papers, one weight-chain set

- Continued at the thinnest grades, ป.1 (162) and ป.5 (163), with four
  Salesian word-problem finals:
  - `mathematics/level/primary-1/3987-1-2563-1-3.pdf` (1/2563): 20 items and a
    fill-in, digest item 21.
  - `mathematics/level/primary-1/3990-1-2563-1-3.pdf` (1/2563): 20 items.
  - `mathematics/level/primary-5/4706-5-2564-1-3.pdf` (1/2564): fractions and
    decimal measures, 20 items.
  - `mathematics/level/primary-5/4697-5-2564-2-3.pdf` (2/2564): percent and
    the unitary method, 20 items and two fill-ins.

  All 83 answers were recomputed and agree with the printed keys.
- **Sets.** Existing units cover both ป.1 papers and all but one ป.5 item.
  The one new set is `related_weights_chain_p5`, from 4706 item 20: B is k ขีด
  heavier than A, C is 2 or 3 times B, and the question asks for C + B.
  - Its named slips are: ขีด read as 10 g or as 1 kg, the multiple taken of
    A, C alone, and all three added.
  - The set draws how many slips fall below the answer, and
    `test_math_bank_primary5_chain.py` rebuilds the weights in grams and
    checks the rank spread.
- **Claims.** `docs/for_admin/sheet_digestion_primary15_four.py` claims all
  83 items exactly once. Knowledge validation: 2,156 units, zero problems.
  All four papers reach generated.
- ป.5 rises from 163 to 164 sets; ป.1 stays at 162.
- **Validation.** The targeted batch passed (35,187 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-03 — Three Primary 4 and 5 fraction, decimal and volume sets

- With ป.4 and ป.5 thinnest at 162 maths sets, digested four Salesian
  word-problem midterms of 20 multiple-choice items each:
  - `mathematics/level/primary-4/4530-4-2565-2-3.pdf` (2/2565): fractions and
    decimals.
  - `mathematics/level/primary-4/4536-4-2565-1-3.pdf` (1/2565): large
    numbers, ×, ÷.
  - `mathematics/level/primary-5/4718-5-2565-1-3.pdf` (1/2565): fractions,
    decimal lengths and weights.
  - `mathematics/level/primary-5/4712-5-2565-2-3.pdf` (2/2565): box volume,
    percent as decimals.

  All 80 answers were recomputed and agree with the printed keys. Oddities
  kept as printed and noted in the transcripts:
  - 4536 item 13 says "เสื้อโหล" but counts ตัว with no dozen conversion.
  - 4712 items 15–16 have garbled distractors.
- **Sets.** `fraction_three_step_p4` (same-denominator have / give / get
  stories), `decimal_related_total_p4` (B has x more or less than A; find the
  total) and `boxes_for_liquid_p5` (litres into boxes, rounding up), placed in
  `math_stages.py`. Existing sets cover everything else.
  - Each set draws how many named slips fall below the answer.
  - The decimal set's first draft always put the answer in the same sorted
    place. The fraction set's put it in one place 65% of the time. Ten-baht
    and one-part slips on both sides fixed them; the commonest place is now
    at most 53%.
  - `test_math_bank_primary45_three.py` recomputes the answers (parts counted
    one at a time, satang summed, boxes filled one by one) and checks the rank
    spread.
- **Claims.** `docs/for_admin/sheet_digestion_primary45_four.py` claims all
  80 items exactly once. It adds `primary4-fractions.json`,
  `primary4-decimals.json` and `primary5-volume.json`. Knowledge validation:
  2,155 units, zero problems. All four papers reach generated.
- ป.4 rises from 162 to 164 sets and ป.5 from 162 to 163.
- **Validation.** The targeted batch passed (34,529 passed, 15 skipped, plus
  904 in the new test file), and all earlier golden draws are unchanged. Ruff
  passes.

### 2026-12-03 — Six Primary 3 capacity, money and multi-step sets

- Continued at ป.3 (162 maths sets) with two Salesian word-problem finals.
  Each has 20 four-choice items and two fill-ins, digest items 21–22:
  - `mathematics/level/primary-3/4339-3-2564-1-3.pdf` (1/2564): weight,
    capacity, ×, ÷, and sentence-to-story.
  - `mathematics/level/primary-3/4345-3-2565-2-3.pdf` (2/2565): ×, ÷, baht and
    satang, multi-step.

  All 44 answers were recomputed and agree with the printed keys.
  - 4345 item 18 reads as "week 3 = 2 × (weeks 1 and 2 combined); how many in
    week 3", which gives the key's 7,012. The transcriber's literal reading
    (all three weeks, week 3 = 2 × week 1) gives 6,300, which is not offered.
    The transcript notes both readings.
- **Sets.** All six are placed in `math_stages.py`:
  - `litre_ml_difference_p3`: litres and millilitres, with borrowing.
  - `per_month_from_period_p3`: half a year as 6 months, a week as 7 days.
  - `packs_items_price_p3`: packs × items per pack × price each.
  - `story_for_sentence_p3`: the story for a single × or ÷ sentence. The
    other choices tell ÷/×, −, + with the same numbers.
  - `subtract_baht_satang_p3`: baht and satang, with borrowing.
  - `share_bill_satang_p3`: a decimal-baht bill shared equally.

  Every numeric set draws how many of its named slips fall below the answer;
  `test_math_bank_primary3_four.py` checks that no sorted position exceeds
  60%. Two first drafts failed that check: candidates collided, which left
  one side short. A ten-baht slip on each side fixed them.
- **Claims.** `docs/for_admin/sheet_digestion_primary3_four.py` claims all 44
  items exactly once, adding nine units and reusing fourteen. Knowledge
  validation: 2,141 units, zero problems. Both papers reach generated.
- ป.3 rises from 162 to 168 sets.
- **Validation.** The targeted batch passed (35,068 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-03 — Two Primary 2 discount and pooled-packing sets

- With ป.1 to ป.5 level at 162 maths sets, continued at ป.2 with two Salesian
  word-problem papers:
  - `mathematics/level/primary-2/4172-2-2565-1-3.pdf` (midterm 1/2565): 20
    three-choice three-digit add and subtract stories.
  - `mathematics/level/primary-2/4151-2-2564-2-3.pdf` (final 2/2564): 20
    three-choice division and two-step stories, and a five-part pictograph
    fill-in, digest items 21–25.

  All 45 answers were recomputed and agree with the printed keys.
- **Sets.** `price_after_discount_p2` (pay after a discount, or the tag price
  from the paid amount) and `pool_then_pack_p2` (two baskets pooled, then
  packed), placed in `math_stages.py`.
  - Both first drafts had a numeric `rank` cue: every authored mistake fell
    on one side of the answer, or straddled it as ±1. The discount set now
    pairs an operation swap with a slip on the other side. The packing set
    draws how many of its named slips fall below the answer: packing each
    basket on its own, one basket only, or a dropped or extra carried ten.
    The answer's commonest sorted position is now at most 56%.
  - `test_math_bank_primary2_six.py` recomputes the answers by filling bags
    one at a time and stepping the price a baht at a time, and checks the rank
    spread.
- **Claims.** `docs/for_admin/sheet_digestion_primary2_six.py` claims all 45
  items exactly once, adding three units and reusing fifteen. 4151 item 16
  (several items, then change) is covered by `mixed_ops_word_problem_p2`.
  Knowledge validation: 2,132 units, zero problems. Both papers reach
  generated.
- ป.2 rises from 162 to 164 sets.
- **Validation.** The targeted batch passed (32,998 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-03 — Two Primary 1 twins and dozen sets

- Continued at ป.1, thinnest at 160 maths sets, with two Salesian
  word-problem midterms. Each has 20 three-choice items:
  - `mathematics/level/primary-1/4002-1-2564-1-3.pdf` (1/2564): one-digit
    stories.
  - `mathematics/level/primary-1/3996-1-2564-2-3.pdf` (2/2564): two-digit
    stories.

  All 40 answers were recomputed and agree with the printed keys.
- **Sets.** Existing sets cover all of 4002 and most of 3996. The new ones are
  `twin_ages_total_p1` (the stem says only "twins", so the equal ages must be
  inferred) and `one_dozen_and_more_p1` (1 โหล plus or minus a two-digit
  amount), placed in `math_stages.py`. The twins draft had the answer always
  the largest choice. A "third person counted" distractor fixes that.
  `test_math_bank_primary1_three.py` recomputes both answers by counting.
- **Claims.** `docs/for_admin/sheet_digestion_primary1_three.py` claims all 40
  items exactly once, adding two units and reusing seven. Knowledge
  validation: 2,129 units, zero problems. Both papers reach generated.
- ป.1 rises from 160 to 162 sets. ป.1 to ป.5 now all stand at 162.
- **Validation.** The targeted batch passed (32,108 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-02 — Three Primary 4 time and pack-sales sets

- Continued at ป.4, thinnest at 159 maths sets, with two Salesian
  word-problem finals. Each has 20 four-choice items and two fill-ins, digest
  items 21–22:
  - `mathematics/level/primary-4/4527-4-2565-2-3.pdf` (2/2565): time and
    multi-step money stories.
  - `mathematics/level/primary-4/4533-4-2565-1-3.pdf` (1/2565): large-number
    operations and rectangles.
  
  All 44 answers were recomputed and agree with the printed keys. Two
  oddities:
  - 4527 item 6 keys "June 2555 to December 2564" as 9 ปี 7 เดือน, counting
    both end months. Because that convention is questionable, it is claimed
    under the existing year-and-month unit and no set copies it.
  - 4533 item 12 prints "ผล" for a leftover in kilograms.
- **Sets.** `pack_then_sell_p4`, `end_time_after_duration_p4` and
  `tasks_in_hours_p4`, placed in `math_stages.py`.
  - The pack-sales distractors are close-magnitude slips: carries dropped,
    quotient digits swapped, the ones partial product left out. A first draft
    had ×10 outliers, which made the answer guessable.
  - `test_math_bank_primary4_three.py` recomputes each answer by filling packs
    one at a time, stepping a clock minute by minute, and laying pieces end to
    end.
- **Claims.** `docs/for_admin/sheet_digestion_primary4_three.py` claims all 44
  items exactly once, adding nine units (including a new
  `primary4-division.json`) and reusing seven. Knowledge validation: 2,127
  units, zero problems. Both papers reach generated.
- ป.4 rises from 159 to 162 sets.
- **Validation.** The targeted batch passed (31,748 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-02 — Two Primary 1 story sets

- Continued at ป.1, thinnest at 158 maths sets, with two Salesian
  word-problem midterms. Each has 20 three-choice items:
  - `mathematics/level/primary-1/4008-1-2565-2-3.pdf` (2/2565): two-digit
    stories.
  - `mathematics/level/primary-1/4014-1-2565-1-3.pdf` (1/2565): one-digit
    stories.
  
  All 40 answers were recomputed and agree with the printed keys.
- **Sets.** Existing sets already cover most of both papers. The new ones are
  `amount_before_using_p1` ("used some, some left, how many at first") and
  `age_years_ago_p1`, placed in `math_stages.py`. `test_math_bank_primary1_two.py`
  recomputes their answers by counting on from the leftover and counting back
  from the present age.
- **Claims.** `docs/for_admin/sheet_digestion_primary1_two.py` claims all 40
  items exactly once, adding two units and reusing eight. Knowledge
  validation: 2,118 units, zero problems. Both papers reach generated.
- ป.1 rises from 158 to 160 sets. Next thinnest: ป.4 (159), then ป.1 (160).
- **Validation.** The targeted batch passed (31,492 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-02 — Five Primary 2 grouping, fill-up and time sets

- Continued at ป.2, thinnest at 157 maths sets, with two Salesian
  word-problem papers. Both have three choices per item:
  - `mathematics/level/primary-2/4166-2-2565-2-3.pdf`: midterm 2/2565, 20
    items.
  - `mathematics/level/primary-2/4169-2-2565-1-3.pdf`: final 1/2565, 20 items
    and a fill-in, digest item 21.
  
  All 41 answers were recomputed and agree with the printed keys. 4166's cover
  heading and instructions were dropped from the transcript, because as `>`
  leads they would have been prepended to every stem. 4169 item 4 prints
  "บาท" for a count of animals; the transcript says "ตัว".
- **Sets.** `groups_and_leftover_p2`, `amount_before_selling_p2`,
  `litres_to_fill_p2`, `times_then_total_p2` and `elapsed_hours_minutes_p2`.
  All are placed in `math_stages.py`, so earlier draws are unchanged.
  `test_math_bank_primary2_five.py` recomputes each answer by repeated
  subtraction, counting up to the brim, repeated addition or walking the clock
  minute by minute.
- **Claims.** `docs/for_admin/sheet_digestion_primary2_five.py` claims all 41
  items exactly once, adding five units and reusing eleven. Knowledge
  validation: 2,116 units, zero problems. Both papers reach generated.
- ป.2 rises from 157 to 162 sets. Next thinnest: ป.1 (158), then ป.4 (159).
- **Validation.** The targeted batch passed (32,368 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-02 — Six Primary 5 percent, perimeter and area sets

- Continued at ป.5, thinnest at 156 maths sets, with two Salesian
  word-problem finals. Each has 20 multiple-choice items and 2 fill-ins
  (digest items 21-22):
  - `mathematics/level/primary-5/4709-5-2565-2-3.pdf` (2/2565): percent,
    profit and loss, unitary method.
  - `mathematics/level/primary-5/4715-5-2565-1-3.pdf` (1/2565): perimeter and
    area of quadrilaterals.
  
  All 44 answers were recomputed and agree with the image answer sheets.
  4709's worked solution to fill-in 2 prints 25,000 × 5/100 where it means
  25/100; its result, 18,750, is right. 4715's "เซติเมตร" typos are
  normalised. 4715 item 3 assumes the rhombi share one side each.
- **Sets:**
  - `profit_loss_price_p5`, `rate_from_two_amounts_p5`: percent.
  - `trapezoid_perimeter_p5`, `rhombus_strip_perimeter_p5`,
    `repeated_quad_area_p5`: quadrilaterals.
  - `dozen_price_count_p5`: unitary method.
  
  All are placed in `math_stages.py`, so earlier draws are unchanged.
  `test_math_bank_primary5_six.py` recomputes every visible answer by a
  separate route: Fractions, counted boundary edges, repeated addition.
- **Claims.** `docs/for_admin/sheet_digestion_primary5_six.py` claims all 44
  items exactly once, adding six units and reusing twelve. Knowledge
  validation: 2,111 units, zero problems. Both papers reach generated.
- ป.5 rises from 156 to 162 sets. Next thinnest: ป.2 (157), then ป.1 (158).
- **Validation.** The targeted batch passed and all earlier golden draws are
  unchanged. Ruff passes.

### 2026-12-02 — Eight Primary 3 weight, capacity and add-subtract story sets

- Continued the text-first strand at ป.3, thinnest at 154 maths sets. Two
  word-problem papers with a readable text layer:
  - `mathematics/level/primary-3/4351-3-2565-1-3.pdf`: Salesian joint final
    1/2565, 20 multiple-choice items and 2 fill-ins (digest items 21-22).
  - `mathematics/level/primary-3/4360-3-2567-2-3.pdf`: 2/2567, 20 items.
  
  Transcribed by `sheet-transcriber` subagents against the renders, with the
  image-only answer sheets read visually. All 42 answers were recomputed and
  agree with the printed keys. 4351's `(จ.33)` indicator codes were removed
  from its stems, as 4360's were. 4351 item 15 "มากกว่า 5 เท่าของ" is keyed as
  plain 5 times; the new set says "เป็น 5 เท่าของ".
- **Sets.** Eight new generators, each placed in `math_stages.py` so no
  existing set changes stage or draws:
  - `mixed_weight_result_p3`, `khit_gram_total_p3`: kg-g with carry or borrow,
    ขีด/กรัม/decimal kg.
  - `mixed_capacity_sum_p3`, `capacity_top_up_p3`: L-mL with carry, filling up
    to capacity, "ลิตรครึ่ง".
  - `which_larger_by_how_much_p3`, `cheaper_then_total_p3`,
    `income_then_expense_p3`: large-number stories.
  - `times_as_much_p3`.
  
  Distractors are the forgotten carry or borrow, the wrong unit factor, the
  opposite operation and one-step answers. `test_math_bank_primary3_eight.py`
  recomputes every visible answer from the stem by a separate route.
- **Claims.** `docs/for_admin/sheet_digestion_primary3_eight.py` claims all 42
  items exactly once, adding seven units and reusing seven. Knowledge
  validation: 2,105 units, zero problems. Both papers reach generated.
- ป.3 rises from 154 to 162 sets. Next thinnest: ป.5 (156), then ป.2 (157).
- **Validation.** The targeted batch passed (33,196 passed, 15 skipped), and
  all earlier golden draws are unchanged. Ruff passes.

### 2026-12-02 — University course exams (exam-venue)

- **Scope.** All 93 university files, transcribed by `sheet-transcriber`
  subagents with every value answer recomputed (SymPy or brute force).
  Proofs, sketches and items with two readings have no `=` line.
  - KKU NETSAT and PSU PMC: claimed in `sheet_digestion_university1.py`.
  - Suranaree (15 calculus papers): `sheet_digestion_university2.py` and
    `sheet_digestion_university3.py`.
  - Burapha (39 papers, 885 questions): calculus I for health science and
    engineering, Engineering Mathematics II, the differential-equations
    courses and contemporary mathematics (finance). `..._university4.py`.
  - Suan Sunandha (26 papers, 500 questions): calculus I-II in Thai,
    abstract algebra and mathematical analysis. `..._university5.py`.
    Papers printed in several versions (Set A/B, or four versions per item)
    have their first version transcribed.
- **Parser.** `transcript.py` now ends a shared lead at the last item its
  "ข้อ a-b" names, starts a new lead between items, splits dotted sub-items
  ("25.1", "13.1.") under their item, and gives a sub-item its own tag.
  Earlier digests whose leads had trailed were re-converted.
- **Units.** 28 new calculus, ODE, transform and finance units in part 4
  (four new topic files: integral applications and polar coordinates at
  แคลคูลัส 2, Fourier series and PDEs at แคลคูลัส 3, everyday finance at ม.5),
  and 16 in part 5 in two new topic files at the level อุดมศึกษา:
  `abstract-algebra` and `real-analysis`. No new sets.
- **Printed keys found wrong.** Suan Sunandha MAC3310 1/2566 final item 8
  (the key's n = 5 makes ℤ₅ × ℤ₅ ≅ ℤ₂₅, which is false) and item 9 (the
  key leaves out the zero polynomial); item 5 has two true choices.
  Suranaree 72901/44 (Calculus II) has four correct choices, and 73103/16
  and 73114/12, 14-16 (Calculus III) have none.
- **Validation.** Knowledge validation: 2,098 units in 1,109 topic files,
  zero problems; 885/885 Burapha and 500/500 Suan Sunandha questions are
  claimed. Full suite: 49,823 passed, 15 skipped. Ruff passes.
- **Disk.** Each university's PDFs were evicted after its bank commit.
- **Left.** No exam-venue maths files remain unclaimed.

### 2026-12-02 — Scanned school entrance papers (exam-venue), scans waves 1-3

- **Scope.** The 31 school-entrance files whose pages are photos or scans,
  transcribed by `sheet-transcriber` subagents with every answer recomputed.
  - Wave 1: KVIS 2568, the four MWIT scans (ครูตั้ม's three are tagged by
    entry year), Triam Udom 2566, Yasothon 2569 and PCSHS 2568.
  - Wave 2: PCSHS 2565, 2560 and the two 2559 papers, Samsen 2558, Patumwan
    2555 and 2560, and สอวน. 2561. The Big Brain practice set inside the
    Patumwan 2560 file repeats Patumwan 2555 items 1-8 and has its own tag.
  - Wave 3: PCSHS 2566 (the second half of 8441), six Satri Withaya papers
    and eight Suankularb papers, including the round 11 and 12 GATE papers.
- **Skipped as not maths or repeated.** These are marked `ignored` with a note:
  - 29919 and 73140 are PCSHS science papers.
  - 3824 and 3825 are full Satri 2569 booklets whose maths is 23486 and 23488.
  - Five wave-1 scans that repeat papers already in the bank.
- **No answer.** Items with two readings that both give a printed choice,
  and items whose figure or digits are unreadable, keep their stem with no
  `=` line and a comment saying why. Examples are Samsen 2558/18, PCSHS
  2565/13, Suankularb GATE 2568/2 and GATE 2569/8 and 21.
- **Claims.** These scripts in `docs/for_admin/` use the wave-2b `extend`
  pattern:
  - `sheet_digestion_entrance_scans1.py` adds four new units.
  - `sheet_digestion_entrance_scans2.py` adds thirteen: divisor counting,
    Latin-square fill, grid paths, logic deduction, calendar weekdays, the
    units digit of powers, Venn regions and others.
  - `sheet_digestion_entrance_scans3.py` adds no units.
  
  All 1656 converted exam-venue questions are claimed. No new sets.
- **Disk.** Each wave's PDFs were evicted with `sheetpipe bank evict` after
  the bank commit.
- **Left.** The 93 remaining exam-venue files are university course exams:
  Burapha, KKU NETSAT, PSU PMC, Suan Sunandha and Suranaree.

### 2026-11-25 — Maths entrance papers (exam-venue), wave 2c

- **Scope.** The remaining readable entrance files. 295 questions, 287
  answered.
  - Satri Siriket's เยาวชนคนเก่งคณิตศาสตร์ 2566 papers: ป.3-4, ป.5-6, ม.1,
    ม.2 and ม.3. The files named `.1/.2/.3` are ม.1-ม.3 by their covers, not
    ป.1-ป.3. Their legacy font encoding means they were read from the renders.
  - The two Patumwan ม.1 entrance recollections (2568, 2569). Every answer
    matches the teacher's worked key printed in the file.
  - The 71-page MWIT 2566 rounds 1-2 compilation, maths items only.
- **Review fixes.**
  - Satri ม.1 had its exam tags at the end of the choice lines, so they
    parsed as choice text. The tags were moved to the stems.
  - In MWIT 2566 item 24, the area notation `[ABC] + [DEF]` parsed as the
    exam tag. It was reworded.
- **Claims.** `docs/for_admin/sheet_digestion_entrance_wave2c.py` uses the
  same `extend` pattern as wave 2b. All 863 entrance questions are claimed.
- **Sets.**
  - Five recurring skills now point at sets that already existed.
  - Nine new stage-3 sets cover others, checked in `test_math_bank_entrance.py`:
    `sum_quotient_numbers_m1`, `telescoping_product_m1`,
    `row_pattern_position_p6`, `reciprocal_power_sum_m3`,
    `ratio_after_removal_m1`, `periodic_schedule_p4`,
    `percent_after_adding_p6`, `count_multiples_either_p6` and
    `british_flag_m2`.
  - Six recurring skills are left without a set because they depend on 3-D
    pictures or differ too much between papers for one generator. They are
    views and surface area of stacked cubes, digit-triple counts,
    ratio-power relations, number-triple conditions, the isosceles-trapezoid
    figures and the circle tangent to semicircles.
- **Next.** The 49 scanned entrance papers.

### 2026-11-25 — Maths entrance papers (exam-venue), wave 2b

- **Scope.** The MWIT and KVIS ม.4 entrance papers with a readable but
  handwritten or garbled text layer, read from the page renders:
  - MWIT round 1 for 2567, 2568 (รุ่น 35) and 2569;
  - the near-verbatim MWIT 2563 paper;
  - KVIS 2566 and 2569;
  - a KVIS/MWIT exponents compilation.

  That is 144 questions, 112 answered. Most are recollections: items that
  are forgotten, inconsistent or illegible have no answer and a comment
  saying why. Review removed one answer, MWIT 2567/23, whose stated
  condition cannot hold. 10512 is a page-for-page copy of 8355 and is marked
  ignored.
- **Claims.** `docs/for_admin/sheet_digestion_entrance_wave2b.py`. A skill
  already claimed in waves 1 and 2a gets these tags on the same unit
  (`extend`), so recurring skills show up across papers. Two loose set
  matches were dropped.
- **New sets.** Eight stage-3 sets cover the skills that recur across two
  or three entrance papers:
  - `digit_position_m1`, `catch_up_time_m1`, `consecutive_product_m1` and
    `number_base_m1`;
  - `defined_operation_p6`, `square_circle_radius_m3`,
    `circle_petal_area_p6` and `real_power_roots_m2`.

  `test_math_bank_entrance.py` checks each answer independently. All 568
  entrance questions are claimed.
- **Next.** The five garbled Satri Siriket papers (primary), the 71-page
  MWIT 2566 file and the two Patumwan answer files, then the scans.

### 2026-11-25 — Maths entrance papers (exam-venue), wave 2a

- **Scope.** The readable primary-level entrance papers: Samsen Pre-Test 2568
  and the two 2567 papers (2 and 3 ธ.ค. 66), Roi-et Pre-Gifted 2568 and NUD
  Prep Test 2019. 172 questions, 167 answered. None of the papers prints a
  key. Five items are left unanswered because their printed choices cannot
  hold the correct value, and each has a note.
- **Set aside (marked ignored for maths, with notes):**
  - The three PCSHS "Science Mathematics Test" papers (2566–2568) are science
    only. The two scanned 2568 PCSHS files may hold the maths paper.
  - Triam Udom Phatthanakan 106401 is a programme brochure.
  - 8520 is a second export of MWIT35 round 1.
- **Claims.** `docs/for_admin/sheet_digestion_entrance_wave2.py`, with units
  in `entrance-primary-*.json`. The two Samsen 2567 papers share one template,
  and their items 12 and 13 swap places, so one unit claims the item in both.
  Three sampled set matches were dropped because they did not practise their
  skill.
- **New sets.** The skills that recur across papers got stage-3 ป.6 sets:
  `math.continued_fraction_p6`, `math.work_backwards_p6` and
  `math.number_group_relation_p6`. `test_math_bank_entrance.py` checks their
  answers independently. 23 one-off skills remain without a set.
- **Next.** The 16 readable but garbled or handwritten papers (Satri Siriket,
  KVIS, the MWIT recollections, Patumwan), then the scans.

### 2026-11-25 — Maths entrance papers (exam-venue), wave 1

- **Scope.** The maths school-entrance papers under
  `mathematics/exam-venue/`: 74 papers from 14 venues. 25 have a text layer;
  49 are scans. Wave 1 is the eight readable papers: POSN Bangkok camp-1
  selection 2566–2569, the Triam Udom ม.4 recollections 2564, 2565 and 2569,
  and MWIT ม.4 2569 round 2.
- **Transcription.** One `sheet-transcriber` per paper, then a spot-check of
  every paper against its renders and a recomputation of a sample of answers.
  None of the papers prints a key, so every answer is derived. The review
  fixed POSN 2566/4 (4624), 2568/12 (a misread word), 2567/3 (5^(y/2)) and
  2566/15 (the largest member of S, 9640). It also removed eight Triam Udom
  2569 answers that had been copied from the file's highlighted key or that
  depend on an unreadable figure. 257 questions, 233 answered.
- **Duplicates.** POSN camp-1 2566–2569 had already been digested from
  `posn-math/posn1-6x-math.pdf`, with a set per question. These copies are
  claimed by those sets' units. Comparing the two digests against the
  originals' renders and text:
  - Three existing sets misread their originals and were corrected, with the
    maintainer's agreement (their draws change):
    - `math.posn2568_q10`: (x − y)ᶻ is a power, so the answer is 16807, not 35.
    - `math.constrained_race_rank_pairs_olympiad` (2569/26): F finishes after
      D and A but before C.
    - `math.conditional_switch_passes_olympiad` (2569/29): the passes switch
      on, off, on; the answer is 1182.
  - 2569/5 (−5P²) and 2569/20 (EA = 8) were right in the originals; the
    Bangkok copy has the typos.
- **Claims.** `docs/for_admin/sheet_digestion_entrance_wave1.py`: all 257
  questions are claimed. The non-POSN papers use 105 units in
  `entrance-*.json`, each pointing only at sets sampled to practise it.
  Decision (user): reuse existing sets, and add sets only for skills that
  recur across papers.
- **New sets.** The four recurring skills got stage-3 sets:
  `math.train_passing_m3`, `math.probability_transfer_m5`,
  `math.tangential_trapezoid_m5` and `math.conjugate_root_cubic_m4`. Their
  answers are re-derived in `test_math_bank_entrance.py`. 43 one-off skills
  remain without a set (`sheetpipe plan`).
- **Next.** The other 17 readable papers, then the 49 scans.

### 2026-10-21 — POSN chemistry 2560, eleventh octet and liquids batch

- Visually checked MC31–MC32 on p9 and MC33 on p10. Added independent
  solvers, generators and knowledge claims for all three.
- IF₄⁺ has ten electrons around I while the other printed species have
  octets. MC32's printed ClH₃ is handled as a formal AX₃E₂ model rather than
  a claim about an isolable gas. MC33 states a fixed molecular separation
  when comparing attractive force, so cooling does not change the pair
  force law.
- `verify posn2560_chemistry`: 33/33 green, 102 variant checks, all
  independent. Knowledge validation: 804 units in 670 files, zero problems;
  source coverage: 33/70. Only the three new golden keys were added.
- Targeted wave validation: 229 sheet/set checks and 16,343 affected
  registry, provenance, safety, golden and layout checks passed. Ruff and
  whitespace checks passed. Full suite deferred until all 70 questions are
  complete.

### 2026-10-21 — POSN chemistry 2560, tenth shape, names and bond batch

- Visually checked MC28–MC30 on p9, including MC29's four-row naming table
  and MC30's four reactions. Built solvers, generators and knowledge claims.
- MC28 uses an explicit Lewis/VSEPR model: KrO₂H₂ is AX₄E and seesaw.
  MC29 has **no incorrect printed choice**: all four formula–name pairs match.
  The generator asks for the number of mismatches (zero for the source) and
  variants introduce one to three mismatches. MC30 restores the C=C bond
  marks absent from the PDF's displayed reaction formulas.
- `verify posn2560_chemistry`: 30/30 green, 93 variant checks, all
  independent. Knowledge validation: 801 units in 667 files, zero problems;
  source coverage: 30/70. Only the three new golden keys were added.
- Targeted wave validation: 210 sheet/set checks and 16,331 affected
  registry, provenance, safety, golden and layout checks passed. Ruff and
  whitespace checks passed. Full suite deferred until all 70 questions are
  complete.

### 2026-10-21 — POSN chemistry 2560, ninth polarity and bonding batch

- Visually checked MC25–MC27 on p9. Built solvers, generators, and knowledge
  claims for all three. PF₅ is nonpolar by dipole cancellation; CaCO₃ has
  ionic lattice bonding and covalent bonds within carbonate.
- MC27's textbook answer O₃ uses a donor–acceptor Lewis drawing. The
  adaptation explicitly treats the arrow as electron-pair bookkeeping and
  acknowledges the equivalent O–O bonds of the resonance hybrid.
- `verify posn2560_chemistry`: 27/27 green, 83 variant checks, all
  independent. Knowledge validation: 798 units in 664 files, zero problems;
  source coverage: 27/70. Only the three new golden keys were added.
- Targeted wave validation: 191 sheet/set checks and 16,319 affected
  registry, provenance, safety, golden and layout checks passed. Ruff and
  whitespace checks passed. Full suite deferred until all 70 questions are
  complete.

### 2026-10-21 — POSN chemistry 2560, eighth VSEPR batch

- Visually checked MC22–MC23 on p8 and MC24 on p9. Built solvers,
  generators, and knowledge claims for all three.
- MC22 pairs tetrahedral BF₄⁻ with POCl₃; variants also exercise square
  planar, seesaw and trigonal-pyramidal shapes. MC23 compares each molecule's
  smallest bond angle, using NIST geometry data for ClF₃, ClF₅ and OCl₂.
  MC24 counts only central-atom lone pairs; XeF₂ has three in the source.
- `verify posn2560_chemistry`: 24/24 green, 74 variant checks, all
  independent. Knowledge validation: 795 units in 661 files, zero problems;
  source coverage: 24/70. Only the three new golden keys were added.
- Targeted wave validation: 172 sheet/set checks and 16,307 affected
  registry, provenance, safety, golden and layout checks passed. Ruff and
  whitespace checks passed. Full suite deferred until all 70 questions are
  complete.

### 2026-10-21 — POSN chemistry 2560, seventh precipitation and bonding batch

- Visually checked MC19–MC21 and MC20's five-row table on p8. Built
  solvers, generators and knowledge claims for all three.
- MC19 uses spectator cancellation to produce the Pb²⁺/SO₄²⁻ net ionic
  equation. MC20's printed "covalent" category fits B, D and E; its
  generated prompt specifies the covalent substance whose aqueous solution
  conducts, identifying D uniquely. MC21 selects NO⁺ by N–O bond order and
  checks against experimental bond lengths; variants add neutral NO to
  enable four distinct choices.
- `verify posn2560_chemistry`: 21/21 green, 65 variant checks, all
  independent. Knowledge validation: 792 units in 658 files, zero problems;
  source coverage: 21/70. Only the three new golden keys were added.
- Targeted wave validation: 153 sheet/set checks and 16,295 affected
  registry, provenance, safety, golden and layout checks passed. Ruff and
  whitespace checks passed. Full suite deferred until all 70 questions are
  complete.

### 2026-10-21 — POSN chemistry 2560, sixth nuclear and bonding batch

- Visually checked the three nuclear equations and the hydrogen comparison
  on p7, then the hydrogen-halide boiling choices on p8. Built solvers,
  generators and knowledge claims for MC16–MC18.
- MC16 balances (A,Z) separately: neutron, deuteron, and Ra-226. MC17's
  adaptation directly asks valence counts because the printed oxidation-state
  distractor has a fluorine exception. MC18 uses normal boiling-point data
  and the HF hydrogen-bonding exception.
- `verify posn2560_chemistry`: 18/18 green, 56 variant checks, all
  independent. Knowledge validation: 789 units in 655 files, zero problems;
  source coverage: 18/70. Only the three new golden keys were added.
- Targeted wave validation: 134 sheet/set checks and 16,283 affected
  registry, provenance, safety, golden and layout checks passed. The q18
  safety rule rejected a direct method reference; its lambda replacement
  passed the specific rerun. Ruff and whitespace checks passed. Full suite
  remains deferred until all 70 questions are complete.

### 2026-10-20 — POSN chemistry 2560, fifth oxides and halogens batch

- Visually checked MC13–MC14 on p6 and MC15 on p7. Built independent
  solvers, generators, and knowledge claims for all three.
- MC13 identifies P₄O₁₀ and Cl₂O₇ as acidifying oxides. MC14 uses the
  source's general solubility-rule model for BaSO₄, BaHPO₄, and MgHPO₄;
  actual precipitation depends on concentration and pH. MC15 adds the
  distinctness condition omitted by the printed stem, making X=Cl,
  Y=I, and Z=Br unique.
- `verify posn2560_chemistry`: 15/15 green, 47 variant checks, all
  independent. Knowledge validation: 786 units in 652 files, zero problems;
  source coverage: 15/70. Only the three new golden keys were added.
- Targeted wave validation: 115 sheet/set checks and 16,270 affected
  registry, provenance, safety, golden and layout checks passed. The frozen
  registry count was updated from 4,473 to 4,476 and its one failing check
  was rerun successfully. Ruff and whitespace checks passed. Full suite
  deferred until all 70 questions are complete.

### 2026-10-20 — POSN chemistry 2560, fourth atomic-structure batch

- Visually checked MC10's orbital diagrams on p5 and MC11–MC12's tables on
  p6. Built solvers, generators and knowledge claims for all three.
- Cross-checked MC11 against PubChem empirical/covalent radii and NIST
  ionization energies. None of the four printed answer pairs is correct;
  the generated question asks the corrected rankings.
- `verify posn2560_chemistry`: 12/12 green, 38 variant checks, all
  independent. Knowledge validation: 783 units in 649 files, zero problems;
  source coverage: 12/70. Only the three new golden keys were added.
- Targeted wave validation: 96 sheet/set checks and 16,259 affected registry,
  provenance, safety, golden and layout checks passed. Ruff and whitespace
  checks passed. Full suite remains deferred until all 70 are complete.

### 2026-10-20 — POSN chemistry 2560, third atomic-structure batch

- Visually checked source p5 and built solvers and generators for MC7–MC9.
  The printed underlines on MC9 identify sulfur, chlorine and gold, so the
  verified source oxidation-state answer is (+6,+7,+1).
- Added three knowledge claims and linked the new keys to the supplemental
  chemistry registry; bank progress is 9/70 and remains `converted`.
- `verify posn2560_chemistry`: 9/9 green, 29 variant checks, all independent.
  Knowledge validation: 780 units in 646 files, zero problems; source
  coverage: 9/70. Only the three new golden keys were added.
- Targeted wave validation: 75 sheet/set checks and 16,247 affected registry,
  provenance, safety, golden and layout checks passed. Ruff and whitespace
  checks passed. The full suite remains deferred until all 70 are complete.

### 2026-10-20 — POSN chemistry 2560, second atomic-structure batch

- Visually rechecked p3's perforated cathode/anode diagram and reviewed MC1,
  MC2 and MC5; source choices ง, ค and ง are reproduced by the stated
  physical or chemical models. Built three independent solvers, generators,
  knowledge claims and named distractors. No source artwork was shipped.
- `verify posn2560_chemistry`: 6/6 green, 19 variant checks, all independent.
  Knowledge validation: 777 units in 643 files, zero problems; source
  coverage: 6/70. Only the three new golden keys were added.
- Targeted sheet/solver checks: 6,526 passed, 4 skipped. Registry and safety
  batch: 16,233 passed; its two initial failures were stale frozen sheet
  counts and the generated set index, both corrected. The affected checks
  passed on rerun; Ruff and whitespace checks passed. Full suite deferred
  until the whole 70-question sheet is complete.

### 2026-10-20 — POSN chemistry 2560, first atomic-structure batch

- Created isolated worktree `.worktrees/posn-chemistry-2560` on
  `codex/posn-chemistry-2560` from `457822b`; existing physics work stayed in
  the original checkout. The worktree shares the ignored source bank and venv.
- Fetched the 2560 chemistry paper from LFS and split both parts separately:
  all 70 questions accounted for, including the printed `9 .` heading.
  Raw extraction and review notes are private-bank commit `c138e7d`.
- Visually checked source p4 and built three independently checked solvers
  and generators (MC3, MC4, MC6), with three knowledge claims and nine named
  mistakes. No full copied source text or source PDF is published here.
- `verify posn2560_chemistry`: 3/3 green, 10 variant checks, all independently
  checked. Knowledge validation: 774 units in 640 files, zero problems;
  source coverage: 3/70. First generator/solver batch: 39 checks passed.
  Existing golden fixtures are unchanged; only three new keys were recorded.
- Required full run: 38,977 passed, 13 skipped, seven failures all caused by
  omitting the new chemistry cohort from the frozen-baseline subtraction, and
  two setup errors because the sandbox denied binding a localhost HTTP server.
  Fixed the subtraction; all nine failed/error checks then passed, with local
  server access for the two explorer tests. Ruff and whitespace checks pass.
  The full suite was not repeated after this isolated cohort repair; the
  affected registry/curriculum checks were rerun separately.
- Final focused registry/curriculum/layout/solver checks: 64 passed. The final
  diagnostic label describes the oxide distractor as assuming metal charge +1.
  Its final generator/golden checks: six passed; no existing golden entry changed.
- Keep this paper partial; next items are MC1–2 and MC5, then MC7 onward.

### 2026-09-30 — session 1
- Surveyed existing pieces; wrote this plan.
- Phase 1 done: `bank.py`, CLI, 13 tests, first scan committed.
  `test_sheetpipe.py` still green (1301 passed, 4 skipped).
- Measured the bank (see §4, §5): source-tag formats, glyph-damage classes.
- Moved `new_sheet/`, `review_sheet/`, `teaching_plan/` into the bank (see §5
  for the post-merge step) and annotated the derived ones as `ignored`.
- Installed Tesseract + Thai. Added `thai.py` (table repair), `ocr.py`
  (scanned-page fallback in `extract`/`scaffold`, `sheetpipe ocr`),
  `bank scan --reprobe`. Tests: `test_sheetpipe_ocr.py` (12). The sheetpipe
  and wave E/F suites pass (3,687 passed).
- Built per-document font repair (`fontfix.py`), with PyThaiNLP installed.
  6,503 hits of damage cut to 16.
- Built the `choice-block` splitter (`choiceblock.py`) and `sheetpipe
  convert`. All of rathcenter's choice-block files are converted:
  173 files, 1,071 questions, digests committed under `openthaiknowledge-bank/_digest/`.
- Probe: added the `book` and `scan` layouts and `scan_pages`; the bank gained
  an `items` field. The sheetpipe suites pass (1,342 passed).
- User decision: **bank PDFs tracked with Git LFS** (see §2 and the merge
  note in §5). Pointer-safe tests and scan.
- Phases 3–5 for probability, end to end: 15 knowledge units, `plan` found 6
  gaps, and 6 new generators (brute-force-verified) closed them. The six
  probability sheets are `generated`. Suites pass: core, stages, curriculum,
  choice counts, answer length (7,873), plus the sheetpipe and new-type tests.
- Digest quality issues seen while authoring (not yet fixed):
  - The math font in some A-level files maps digits to symbols
    (`$` = 1, `&` = 0), so those choices read wrong.
  - `(1) 1 ความน่าจะเป็น.pdf` item 7 swallowed a pasted exam page (its
    questions 28–30).
  - The units' `note` fields record both.
- **Next:** repeat the Phase 3–5 loop topic by topic. The digests already
  exist for 1,071 questions across 17 math topics. Or pick up Phase 2's long
  tail (`(สสวท)` files: Latin-1 repair, numbered splitter, OCR).

### 2026-10-02 — session 2
- Rebased the branch onto main (36 commits; no conflicts). The repo-wide suite
  passes (10,257) but now takes ~31 min, so give it a 45-min limit.
- User decision: the picture-maths sheets are transcribed by eye in session,
  not through a model API. Built `transcript.py`; chapter 3 transcribed,
  claimed and closed (3 new sets).

### 2026-10-02 — session 3
- Chapter 11 (จำนวนเชิงซ้อน) closed: files 5–7 and ท้ายบท transcribed by four
  parallel subagents (~25–65k tokens each), spot-checked against the photo
  pages, converted with files 1–4: 8 files, 255 questions, 241 answered (the
  rest are proofs and drawings). All claimed in `complex.json`.
- One new unit, `complex.polynomial-solve` (factor theorem, then the quadratic
  formula over ℂ), and its set `complex_polynomial_solve_m5` in
  `math_bank_complex.py`, placed in the complex path's stage 3. Its test
  compares every root set with SymPy's and pins three textbook answers.
- Chapter 12 (หลักการนับ) closed: 6 files, 137 questions, 136 answered (one
  proof), claimed in `counting.json` and `permutation.json` by existing units;
  no new gap. Figure items (2.1 items 5–6, 2.3 item 5) were re-derived from
  the renders. The chapter-end transcript records the manual's readings of
  ambiguous wording (rectangles exclude squares; one chess pair, not a full
  pairing).
- Chapter 13 (ความน่าจะเป็น) closed: 4 files, 193 questions, 191 answered
  (a tree diagram and a proof), claimed in `probability.json` by existing
  units; no new gap. The figure items (ท้ายบท 7 wheel, 45 snakes and ladders,
  47 grid route) were checked against the renders.
- Chapter 17 (ตัวแปรสุ่ม) closed: 5 files, 146 questions, all answered. Two
  new units in `random-variables.json`: `random.discrete-uniform` (covered by
  the existing `uniform_distribution_m6`) and `random.distribution-variance`
  with a new set `random_variable_variance_m6` (stage 1; probability or
  frequency table → Var, or σ of a symmetric three-point law), tested against
  SymPy's `FiniteRV` and pinned to 4.2ข item 1 and ท้ายบท items 2–3.
- Manual slips recorded in the transcripts: 4.3 item 10 prints σ² ≈ 0.0289
  from a rounded σ (exact 1/36); 4.2.2 item 6.3's setup says p = 0.1 but
  computes with 0.2. Normal-table answers keep the manual's 4-place values,
  with a comment wherever the exact value differs.
- Chapter 14 (ลำดับและอนุกรม) closed: 10 files, 369 questions, 363 answered
  (the rest are proofs). One new unit, `sequence.terms` (terms from a general
  term or a recursion), with the set `sequence_terms_m6` in
  `math_bank_sequences.py` (stage 1 of ลำดับเลขคณิต), checked against
  SymPy's `rsolve` and pinned to 1.1.1 item 2. `series.sequence-limit` now
  states the rⁿ cases its set already practised. Everything else fits existing
  units.
- Manual errors recorded in the ท้ายบท transcript: 21.3 (limit −1, not 0),
  23 (x = ±2 also converge: r = 1), 53 (2,001,942.08, digits swapped), 60
  (51,000 for 510,000 in the working); 1.1.3 item 1.4 prints ratio −1 for 1/3.
  Transcribers that skipped the manual comparison (files 4 and 7) were checked
  by hand against the answer pages' text layer.
- Transcribers must not run while the suite runs if the claim step follows:
  `convert` rewrites `bank.json`, which the suite reads, so convert after.
- Chapters 15 (แคลคูลัส, 10 files, 452 questions), 16 (สถิติ, 2 files), 8's
  ท้ายบท (134 questions, 40 of them proofs) and the two stray `(1)` files
  closed; the bank has no picture-maths file left without a transcript.
  Calculus and trigonometry fit existing units (three existing sets added to
  `covered_by`: `higher_order_derivative`, `indefinite_integral_basic`,
  `continuity_check`/`continuity_k`). Two new units for the stray exam items,
  each with a set: `real.remainders` → `remainder_arithmetic_m4` (stage 3 of
  การหารพหุนาม) and `matrix.power-cycle` → `matrix_power_cycle_m5` (stage 3 of
  เมทริกซ์), checked by brute force and SymPy and pinned to the exam answers.
- Manual errors recorded: แคลคูลัส ท้ายบท 58 (36.83 km, so the 450-baht cap,
  not 25.33 km / 380 baht) and 60 (17/4, not 2); 2.1ก 1.2's table repeats
  rows; 2.8.3 item 8 says วินาที for นาที; ตรีโกณมิติ ท้ายบท 20.10
  (3π/4, not ∅).

### 2026-10-13 — POSN archive local extraction

- The official POSN mathematics archive supplied 25 PDFs. Seven selection
  papers already have green 30-question packages; the other 18 papers were
  extracted locally into the ignored `openthaiknowledge-bank/_local_digest/posn_math/`
  folder, yielding 284 numbered questions and page renders for visual review.
- The scanned 2565 national paper was hand-transcribed locally: 10 questions,
  six with independently checked answers and four proof prompts. The 2554
  paper's 15 pages of worked solutions were kept separate from its 12 prompts.
- Four answers in the 2569 selection paper were checked independently. Two
  original algebra practice sets were added to the public registry, with no
  source text or figures published. All other newly extracted questions still
  require manual figure/notation review, solver checks, and generators.
- The private bank clone was unavailable; the user chose local-only extracts.
  Its tracked index and the bank-wide knowledge coverage stages were not
  advanced. The local progress file records the remaining work.

### 2026-10-13 — POSN bank installation and 2565 national paper

- Restored the private bank clone at `openthaiknowledge-bank/`, preserving the former
  local folder as a sibling backup. Its 25 POSN PDFs and private extracts were
  merged; `bank scan` added 18 exam PDFs and the ignored source manifest.
- Checked and converted the 2565 national transcript: 10 questions, 6 with
  answers and 4 proof prompts. The digest remains in the private bank.
- Claimed questions 2 and 7 with new knowledge units. Original practice sets
  for signed pair sums and recurrence divisibility use independently checked
  solvers; neither publishes source wording or figures.
- Remaining on this paper: questions 1, 3–5, 9 need knowledge mapping and
  suitable generators. The 2569 selection paper and other national papers
  remain in the private review queue.
- Question 8 was checked against its page render. The reduced denominator in
  `aₙ = aₙ₊₁² − aₙ₊₁` is the square of the next term's denominator, forcing
  an infinite rational sequence to consist of integers. Descent leaves only
  the two constant sequences. A shifted original generator and a finite-path
  cross-check now cover the associated knowledge unit.
- Question 6 was checked against its page render. Each disjoint 2×2 block
  holds at most one infected seat if infected seats do not touch and no seat
  receives two transmissions. The 60×60 grid has 900 blocks, so 901 infected
  seats force the stated conclusion. A signal-grid original generator tests
  that block bound, with exhaustive checks on small grids.
- Question 10 was proved using digit sums modulo 9. A multiple of 3 excludes
  infinitely many sums; otherwise one of `n, 2n, …, 9n` supplies any desired
  residue and `n(10^k−1)` supplies a digit-sum increment of `9k` for large k.
  Concatenating these multiples reaches every sufficiently large sum. A
  bounded-count original generator is checked by explicit constructions.
- Question 5 was proved by comparing noncollinear point tuples with the same
  centroid. Any nonzero solution gives a multiplicative character of the
  additive plane; divisibility and the centroid equation force it to be
  constant. An original generator varies the number of points and a nonzero
  coefficient, and independently counts the real roots of the constant
  equation.
- Question 4 was classified by the collision
  `P(0)P(1-u)=P(-v)` for every monic quadratic `P=x²+ux+v`, together with the
  monic construction `x^(n-3)(x³-x)+2` for every `n≥3`. The latter is always
  `2 mod 3`, while products of two values are `1 mod 3`. An original bounded
  degree-count generator covers the unit.
- Question 3 follows by splitting the circle into four right-angle sectors.
  With 543 more blue than pink points overall, one sector has excess at least
  136. Its angular prefix differences change by one at each point, so a prefix
  has excess exactly 100; trimming the boundary yields an acute sector. An
  original four-list prefix-sum generator tests the same pigeonhole and unit-
  step principle without reproducing the source setup. Knowledge coverage is
  8/10; geometry items 1 and 9 remain.
- Page 2 of the 2569 selection paper was reviewed for items 3 and 5. Their
  private digest is explicitly partial (2/30), and the bank entry remains
  `new`. Item 3's fixed-gcd, square-lcm sum is 1500; item 5's real-root product
  after polynomial composition is 35. Two original generators vary the
  parameters, with direct enumeration and exact-root checks respectively.
  The remaining 28 items are not represented by this partial digest.
- Page 3 of that paper was checked for items 8 and 9, extending the partial
  digest to 4/30 while leaving the bank entry `new`. Counting noncollinear
  triples among square-edge marks gives 4736, and counting distinct sums of
  three draws from six powers of three gives 56. Original generators extend
  these to convex polygons and bounded power-sum multisets, with direct
  coordinate and sum-enumeration checks. The other 26 items remain unreviewed
  in the digest.
- Page 3 item 10 and page 4 item 11 of the 2569 selection paper were checked
  against page renders. The explicitly partial digest now contains 6/30 items;
  the bank entry remains `new`. The consecutive obtuse-triangle event has
  probability 1/84, giving requested sum 85. Five-position proper colorings
  with three colors used at most twice number 36. Original generators vary the
  progression gap and capped path-coloring parameters; direct enumeration
  checks both solvers. The other 24 items remain unreviewed in the digest.
- Page 4 items 12 and 13 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 8/30 items; the bank
  entry remains `new`. The probability of three distinct labels from the
  overlapping boxes is 9/20. The six-character code count is 48,000 because
  digits may repeat, while the four vowels must be distinct. Original
  generators vary box overlaps and code alphabets, with independent exhaustive
  checks. The other 22 items remain unreviewed in the digest.
- Page 5 items 15 and 17 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 10/30 items; the bank
  entry remains `new`. Three water depths determine a rectangular box capacity
  of 480 cubic centimeters, and perpendicular chords determine a circle area
  of 65π. Original generators vary box dimensions and chord segments, with
  physical-box and exact-coordinate circle checks. The other 20 items remain
  unreviewed in the digest.
- Page 6 items 18 and 19 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 12/30 items; the bank
  entry remains `new`. Incenter parallels give a sum of three small-triangle
  perimeters equal to the original perimeter, 40. A circle through an altitude
  foot and base midpoint meets a side again at distance 134/13 from the apex.
  Exact-coordinate checks validate both original generators. The other 18
  items remain unreviewed in the digest.
- Page 7 figure items 21 and 22 of the 2569 selection paper were checked
  against the render. The explicitly partial digest now contains 14/30 items;
  the bank entry remains `new`. A circle tangent to two sides and passing
  through a square's center gives square area 8. A tangent and horizontal
  chord give circle area 60 from a triangle area. Exact-coordinate checks
  validate both original generators; source figures remain private. The other
  16 items remain unreviewed in the digest.
- Page 8 figure items 23 and 24 of the 2569 selection paper were checked
  against the render. The explicitly partial digest now contains 16/30 items;
  the bank entry remains `new`. Three tangent semicircles give equilateral
  triangle area 27√3, and four equal links give a circle central angle of
  106°. Original generators vary the radius and apex angle, with coordinate
  checks for all tangencies and the circle center. The other 14 items remain
  unreviewed in the digest.
- Page 9 items 25 and 26 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 18/30 items; the bank
  entry remains `new`. Minimizing the squares of the final three labels gives
  208 for the first six. The racing conditions allow five distinct pairs of
  first- and third-place finishers. Original generators vary the fixed sum and
  race constraints; independent exhaustive enumeration checks both solvers.
  The other 12 items remain unreviewed in the digest.
- Page 9 items 27 and 28 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 20/30 items; the bank
  entry remains `new`. The digit-ordering puzzle has eight valid five-digit
  endings, and two equal-share observations give 1,344 chicks initially.
  Original generators vary the target digit sum and redistribution sizes;
  independent enumeration and sharing checks validate them. The other 10
  items remain unreviewed in the digest.
- Page 10 items 29 and 30 of the 2569 selection paper were checked against
  the render. The explicitly partial digest now contains 22/30 items; the
  bank entry remains `new`. Conditional switch passes leave 845 switches on.
  Strictly diagonal-free strip placements give 86 favorable pairs out of
  12×12, so the probability is 43/72 and the requested value is 4372.
  Original generators vary switch divisors and grid dimensions; independent
  set-count and cell-enumeration checks validate them. Eight items remain
  unreviewed in the digest.
- Page 2 items 1 and 2 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 24/30 items; the bank
  entry remains `new`. Expanding shifted squares gives 1086, and simplifying
  the symmetric cubic quotient using the roots' sum and product gives 425.
  Original generators vary the power sums and quadratic roots; direct
  numerical substitution checks both identities. Six items remain unreviewed.
- Page 3 items 6 and 7 of the 2569 selection paper were checked against the
  render. The explicitly partial digest now contains 26/30 items; the bank
  entry remains `new`. Checking all three coefficient swaps gives the unique
  positive integer 11. Reducing the polynomial quotient at a quadratic
  irrational gives exactly 5. Original generators vary the quadratic
  coefficients and reducible quotient; rational-root enumeration and SymPy
  substitution check them. Four items remain unreviewed.
- Page 2 item 4 and page 4 item 14 of the 2569 selection paper were checked
  against their renders. The explicitly partial digest now contains 28/30
  items; the bank entry remains `new`. A nested-radical substitution gives
  minimum parameter 7 for two distinct real solutions. Row fractions and the
  stated size range give a 24-person group. Original generators vary radical
  offsets and row fractions; direct root substitution and integral-headcount
  enumeration check them. Items 16 and 20 remain unreviewed.
- Page 5 figure item 16 and page 6 figure item 20 of the 2569 selection paper
  were checked against their renders. The digest now contains all 30/30 items.
  Vector closure gives the notched hexagon perimeter 80; the area of the
  diagonal 8–15–17 triangle gives (ab+bc+ca)² = 19200. Original generators
  vary side lengths and diagonal squares, with exact-coordinate and direct
  algebra checks. Knowledge coverage is 30/30, the bank entry is `generated`,
  and source figures remain private.
- Question 1 of the 2565 national paper is now solved and mapped. Power of the
  interior point gives the side ratio; outward right-isosceles constructions
  give an SAS similarity, then equal inscribed angles give equal chords.
  Coordinate line-circle intersections independently check the result. An
  original mirrored-rotation ratio generator practices the similarity lemma.
  Knowledge coverage is 9/10; only the geometry proof in item 9 remains.
- The remaining 2565 national geometry item is now solved and mapped.
  A tangent-chord identity places the first intersection on the opposite
  contact chord; two Menelaus applications turn the construction into
  complementary angle bisectors. An original triangle exercise asks for
  the variable segment ratio behind the proof, with exact-coordinate
  checks. Knowledge coverage is 10/10 and the bank entry is `generated`.
- Items 6 and 8 of the 2567 national paper were checked against the page 2
  render. A zero-sum half of the symmetric nonzero integers exists for every
  n at least 2, using opposite pairs and, for odd n, the triple -2,-1,3.
  The opposite midpoint chords of a convex hexagon satisfy UX + WZ = VY as
  directed vectors, giving strict triangle inequalities. Original generators
  exercise the partition classification and the chord cosine relation;
  brute-force subsets and exact midpoint coordinates independently check them.
  The private digest is partial (2/10); the bank entry remains `new`.
- Page 2 items 7 and 9 of the 2567 national paper are now verified. For item
  7, the cubic roots are 1 and a conjugate sixth-root pair; seventh powers
  preserve them, and a multinomial coefficient counts the tuples. For item 9,
  CRT produces consecutive numbers with a prime valuation of exactly one;
  the central binomial coefficient for a=d-1 is divisible by d. Original
  generators vary tuple sizes and prime-square congruences. Independent
  ordered-tuple enumeration, brute CRT search, perfect-power checks, and
  direct binomial divisibility checks support the solutions. The private
  digest is partial (4/10); the bank entry remains `new`.
- Items 3 and 10 of the 2567 national paper are now verified against the
  rendered pages. Normalizing the functional equation and using image-value
  anti-periods forces f(x)=sqrt(c)/x. Concavity equalizes opposite cube roots
  in the cyclic-product problem; one-variable optimization gives the exact
  maximum 4^14/5^10 for the source constraint. Original generators vary the
  constant and the cube-root sum. Exact substitution, symbolic concavity,
  an attaining configuration, and a rational grid check support the results.
  The private digest is partial (6/10); the bank entry remains `new`.
- Items 2 and 4 of the 2567 national paper are now verified against page 1.
  The paired fifth-power divisibility conditions force coprime m,n, then
  incompatible eighth- and twenty-fourth-power congruences unless m=n=1.
  The grid minimum is 2024: a row with at most 22 purple cells forces at
  least 231 columns to have at least 9, while eleven complete 8-by-23 blocks
  attain the bound. Original generators vary modular remainders and block
  dimensions; direct exponentiation, finite search, small-grid brute force,
  and constructive checks independently verify them. The private digest is
  partial (8/10); questions 1 and 5 remain and the bank entry stays `new`.
- The last two 2567 national questions, 1 and 5, are now mapped. Equal arm
  lengths give a directed intersection parameter on BD from both A and C;
  equality forces AB+CD=BC+AD for interior construction points. A coordinate
  model for the acute triangle gives the same slope from D to the two
  right-angle intersections on its circumcircle when AH=2HD. Original
  generators vary the directed parameter and the triangle coordinates;
  exact line and circle intersections check both. The source wording of
  item 1 permits a boundary interpretation that gives a counterexample;
  the private notes record this and the set explicitly uses interior points.
  Knowledge coverage is 10/10 and the bank entry is `generated`.
- Began the 2566 national paper with page 1 items 1 and 4. Wilson's theorem
  reduces the 20-integer product modulo 23 to a quadratic nonresidue unless
  the sum is divisible by 23. Coloring each match by the losing score gives
  a bound of 100 players when every triangle is monochromatic or rainbow,
  contradicting the paper's 101. Original generators vary near-complete
  residue products and sharp color bounds for affine planes of prime order.
  Direct modular products and exhaustive small-plane triangle checks support
  the results. The private digest is partial (2/10); eight items remain, and
  the bank entry stays `new`.
- Page 1 item 3 and page 2 item 9 of the 2566 national paper are now mapped.
  The functional equation has exactly the zero map and the two signed identity
  maps; an exhaustive finite-field search checks the classification on small
  fields. A simple root of a²+a+2023 modulo 7 lifts through every power of 7,
  giving arbitrarily many divisors; brute congruence search checks the first
  levels. Original generators vary the equation's scale and the lifting
  constant and depth. The private digest is partial (4/10); items 2, 5, 6, 7,
  8, and 10 remain pending, and the bank entry stays `new`.
- Page 2 items 6 and 7 of the 2566 national paper are now mapped. Cauchy
  and AM–GM prove the sharp cyclic inequality, with equality when a=b=c;
  exact rational samples check its homogeneous extension. The diagonal-strip
  lamp minimum is n+1: off-diagonal lamp pairs can be replaced by diagonal
  endpoints without increasing the count, after which every diagonal point
  needs a lamp. Exhaustive small placements and independent integer
  optimization support the construction. Original generators vary the
  product constraint and strip length. The private digest is partial (6/10);
  items 2, 5, 8, and 10 remain pending, and the bank entry stays `new`.
- Page 1 item 2 and page 2 item 10 of the 2566 national paper are now mapped.
  Side-weighted coordinates show that the incenter and excenter heights sum
  to BC, putting their midpoint on its perpendicular bisector; exact and
  numerical coordinate checks support a height generator. The flag colors
  are cyclic cosets. A primitive-root sum forces at least three smallest
  color classes for odd vertex count, while prime-power examples force and
  attain p classes; exact-cover enumeration checks small polygons. The
  private digest is partial (8/10); only items 5 and 8 remain pending, and
  the bank entry stays `new`.
- The last two 2566 national questions, 5 and 8, are now mapped. A cotangent
  comparison confines the second viewpoint to a sharp wedge and gives the
  minimum angle 270°−θ; numerical sight-angle checks verify the boundary.
  Coordinates of the two tangent-circle intersections make EF horizontal and
  give PQ=2a(u²+v²−a²)/(u²+v²+a²) when AB=2a; exact rational circle and line
  constructions independently verify EF=PQ+AB. Original numeric variants
  are registered for both topics, and the private digest covers all ten items.
  The bank entry is `generated`.
- Began the 2564 national paper with items 2 and 6. The positive-integer
  recurrence has a unique sequence: its nonnegative quotient would otherwise
  be divisible by arbitrarily large products. The 21-by-21 odd-parity grid
  has 2^400 colorings, since the final row and column are forced by the
  freely chosen 20-by-20 block. Parameterized generators vary the recurrence
  constants and same-parity grid dimensions. Direct recurrence searches and
  exhaustive small-grid counts independently check them. The private digest
  is partial (2/10), and the bank entry remains `new`.
- Items 1 and 7 of the 2564 national paper are now mapped. Coordinates of the
  tangent contact points show their crossing chord meets the isosceles base
  at its midpoint; direct tangent construction checks varied exact triangles.
  The functional equation has only the constant solutions 0 and ±1, since
  f(1) either vanishes identically or forces nonvanishing and then constancy.
  A scaled version varies the two nonzero values; finite-domain enumeration
  and exact substitutions independently check it. The private digest is
  partial (4/10), with six questions remaining and the bank entry still `new`.
- Items 8 and 10 of the 2564 national paper are now mapped. Equal powers of A
  to the two diameter circles force equal side fractions, placing P on the
  A-median; exact line intersections and circle geometry check a height
  generator. Reciprocal pairing puts at least seven roots of a degree-13
  palindromic polynomial in the unit disk, where six angular sectors force
  two roots less than one unit apart. A degree-varying generator counts the
  pairs certified by that argument; independent occupancy optimization and
  reciprocal-root constructions check its bound. The private digest is
  partial (6/10); items 3, 4, 5, and 9 remain, and the bank entry stays `new`.
- Item 3 of the 2564 national paper is now mapped. The reciprocal-sum
  constraint bounds abc and a+b+c by AM–GM; convexity of x^(x−1) minimizes
  a^a bc+b^b ca+c^c ab at a=b=c=3. The scaled generator has attained
  minimum 3(3k)^(3k+2), checked by
  direct evaluation of all small integer reciprocal triples. The private
  digest is partial (7/10); items 4, 5, and 9 remain, and the bank entry
  stays `new`.
- Item 9 of the 2564 national paper is now mapped. Coprime reduction of the
  LCM divisibility condition forces each pair's difference to equal its gcd.
  The least member makes S finite; comparing the least and greatest shows any
  intermediate member would generate an LCM quotient above the greatest.
  A minimum-to-maximum generator covers both possible two-member families,
  with exhaustive small-set checks. The private digest is partial (8/10);
  items 4 and 5 remain, and the bank entry stays `new`.
- Item 4 of the 2564 national paper is now mapped. Each of 21 near-diameter
  chords splits the other 19 gates into groups of 9 and 10 and has 90 distinct
  crossings. Two lotus-pot types force at least 45 of one type, lighting all
  21 paths; two path materials force at least 11 lighted paths of one material.
  A gate-count generator asks for this bound, with direct chord enumeration and
  small exhaustive colourings as independent checks. The private digest is
  partial (9/10); item 5 remains, and the bank entry stays `new`.
- A higher-resolution reading corrected items 3 and 4 and resolved item 5 of
  the 2564 national paper. Item 3 is a^a bc+b^b ca+c^c ab and now uses
  convexity of x^(x−1); item 4 requires 11 lighted paths sharing a material,
  obtained by two pigeonhole steps. Item 5 has 4^k p^4 and odd m,k. Prime-power
  reduction followed by Sophie Germain factorization leaves only (5,5,1),
  verified by direct substitution and a bounded independent search. The
  complete 10/10 digest and all ten generator links are recorded in the bank;
  coverage and plan checks advanced its stage to `generated`.
- Items 1 and 2 of the 2563 national paper are now mapped. Partitioning
  n-cycles into generator classes proves phi(2n)|n!; an Euler-product
  generator varies the quotient and independent tests enumerate reduced
  residues and small cycle groups. A reverse-order elf assignment minimizes
  the latest delivery at floor((N+1)^2/4), with brute-force matching checks.
  The private digest is partial (2/10); items 3–10 remain and the bank entry
  stays `new`.
- Item 3 of the 2563 national paper is now mapped. Tangential kites and squares
  give midpoint Jensen and a scaling identity, which together force additivity.
  A rational-value generator uses this result, with exact repeated-addition
  checks. The private digest is partial (3/10); items 4–10 remain and the bank
  entry stays `new`.
- Item 7 of the 2563 national paper is now mapped. Values at zero and one
  restrict the integer-valued inequality to three functions: zero, one, and
  the indicator of zero. A parameterized generator asks for possible sample
  sums; finite-domain function enumeration checks the classification. The
  private digest is partial (4/10); items 4–6 and 8–10 remain. Item 5's
  three-edge process still needs a complete existence proof.
- Item 10 of the 2563 national paper is now mapped. Polynomial congruence
  forces every value P(m) to divide the fixed factorial offset, so P is
  constant. The source case has only P=±1; a parameterized starting index and
  offset produce a divisor-count generator, checked against direct factorial
  gcds. The private digest is partial (5/10); items 4–6 and 8–9 remain.
- Item 9 of the 2563 national paper is now mapped. Each tractor visits one
  cell per fixed-coordinate-sum diagonal, giving a lower bound of (n−k)²
  unvisited cells. Boundary and nested L-shaped routes attain the bound;
  exhaustive small-grid path combinations check it independently. The private
  digest is partial (6/10); items 4–6 and 8 remain.
- Item 8 of the 2563 national paper is now mapped. Cauchy reduces the cyclic
  fraction sum to a bound in the sums of squares and cubes; power means prove
  the minimum 1 at equal variables. A scaled generator has minimum t⁴, checked
  on exact rational grids. The private digest is partial (7/10); items 4–6
  remain.
- Item 6 of the 2563 national paper is now mapped. With tangent lengths
  x=AF=AE and y=BF=BD, the two angle-bisector intersections on AB satisfy
  AL=x²/(x+y) and AK=x+xy/(x+y). Thus the stated triangles are similar and
  FK=FL=xy/(x+y). Independent coordinate ray reflections check both
  bisectors across acute triangles. The private digest is partial (8/10);
  items 4–5 remain.
- Item 4 of the 2563 national paper is now mapped. Coordinate equations for
  the two circles make their tangents meet AB and AC at height huv/(h²+uv),
  while EF meets the altitude at twice that height. An exact rational
  construction of feet, circumcentres and line intersections checks the
  midpoint generator. The private digest is partial (9/10); item 5 remains.
- Item 5 completes the 2563 national paper. An edge count forces n≡0 or 2
  modulo 3. Boundary-ring capacity forces the inner open grid's side cells to
  alternate, so n must be odd except for n=2. Base constructions and a
  repeatable six-wide frame prove every n≡3 or 5 modulo 6 works. An explicit
  edge-owner test validates constructions through n=61 and tiny boards by
  exhaustive search. All ten items are mapped; the bank entry is `generated`.

### 2026-10-16 — 2562 national paper; science papers indexed

- Cloned the bank. `bank scan` found 177 new non-maths สอวน. papers (physics,
  chemistry, biology, computing, astronomy, geography, earth science, IJSO,
  linguistics). It indexed only their `MANIFEST.json`, `.docx` and `.emf`
  files, all as `ignored`. Their ~1,000 PDFs stay unindexed until fetched;
  they need a science knowledge path that does not exist yet. The user chose
  to finish the POSN maths papers first.
- The 2562 national paper (16th TMO) went through the documented route: a
  transcript in `_transcribed/`, then `convert`. 10 questions; 4 have answers
  (3: f(x) = √(4x + c) with c ≥ 0, not just 2√x; 4: a = ±1; 6: f(x) = x/2;
  9: 4038), and 6 are proofs.
- Ten knowledge units (`olympiad_*.json`) claim the ten items, each covered by
  a new original set in `otk/sets/math/olympiad/`. Their independent checks
  are in `test_math_olympiad_posn_national_2562.py`: coordinates for 1 and 8,
  unbounded search for 2, substitution for 3, enumeration and a bitset parity
  DP (including total 2019) for 4, brute-force bijections for 7, the
  angle-sum bound for 9, and direct factorials for 10. Proof sketches are in
  the bank's `_notes/posn-national-62-math.md`. The bank entry is
  `generated`.
- **Open:** item 5 (Σ(4a − 1)/(2b + 1)² ≥ 1 under abc = 1) has no written proof
  yet. The bound is checked numerically, and the set relies only on the exact
  scaling identity plus that bound. A separable tangent-line proof is
  impossible here; the note says why.
- `test_refactor_characterization` freezes the registry size, now 3,759.
- Remaining POSN maths at `new`: the national papers 2547–2557 (11 papers).

### 2026-10-16 — 2557 national paper

- The 2557 national paper (11th TMO) went through the same route. 8 questions,
  5 answered:
  - 2: f(x) = x and f(x) = −x²;
  - 4: P = ±1, since gcd(2557 + 213·2014, 2557·2556) = 1;
  - 5: k = ∛9 − 1;
  - 6: p = 2, 3;
  - 8: n(n − 1)/2 + 1 cards.

  Items 1, 3 and 7 are proofs.
- Eight knowledge units and eight original sets cover them, checked in
  `test_math_olympiad_posn_national_2557.py`. The bank entry is `generated`.
- Item 7's point E is the one with BE ∥ AD, which gives
  O₁O₂ = AB/(2 sin ∠ADC). The tempting "ABED cyclic" is wrong, and the
  coordinates show why.
- Open: item 2's case f(1) = −1 is proved only for rational x; the step for
  irrational x is only sketched in the note.
- Registry 3,767 sets; enrichment count 310.
- Remaining POSN maths at `new`: national papers 2547–2556 (10 papers).

### 2026-10-16 — 2556 national paper

- The 2556 national paper (10th TMO): 12 questions, 6 answered.
  - 1: 48, because p > 4 includes p = 5; this is not the familiar 240.
  - 2: BC = 3 + √3.
  - 4: five polynomials.
  - 5: n = 21301.
  - 6: f = 0, ±x, ±|x|.
  - 10: (2, 14).
- Twelve knowledge units and twelve original sets cover the paper, checked in
  `test_math_olympiad_posn_national_2556.py`. The bank entry is `generated`.
- A SymPy check caught a sign slip in the item 8 set: a₃ carries (−1)ⁿ⁻¹. The
  minimum variant now uses even n only.
- Item 12's area equality is verified by coordinates only; no synthetic proof
  is written.
- Registry 3,779 sets; enrichment count 322.
- Remaining POSN maths at `new`: national papers 2547–2555 (9 papers).

### 2026-10-16 — 2555 national paper

- The 2555 national paper (9th TMO): 12 questions, read from the renders
  because the text layer misplaces Thai vowels. 3 have answers:
  - 5: f(x) = 2x + 1;
  - 6: n = 197;
  - 8: P/Q = (3n − 1)/(4n − 1).

  The other 9 are proofs.
- Twelve knowledge units and twelve original sets, checked in
  `test_math_olympiad_posn_national_2555.py`. The bank entry is `generated`.
- A TeX trap: a clean-up step strips a coefficient "1" before a letter, so
  `d_1d_2` renders as `d_d_2`. Write subscripts braced, as `d_{1}`.
- Open: item 5's uniqueness proof stops at z = ±1/2, so the set asks only for
  the linear solution. Item 11 is checked by coordinates only.
- Registry 3,791 sets; enrichment count 334.
- Remaining POSN maths at `new`: national papers 2547–2554 (8 papers).

### 2026-10-16 — 2554 national paper

- The 2554 national paper (8th TMO): 12 questions on pages 1–2. Pages 3–17
  are official worked solutions, used only as a cross-check.
- Answers:
  - 2: f ≡ 1.
  - 5: n ∈ {1, 625, 6561, 4100625}.
  - 6: 1005·1006/2011.
  - 10: no such f.
  - 12: 2·3²⁵⁵⁴.

  The first four agree with the official key.
- **The official key undercounts item 12.** It prints 3² + 3¹²⁷⁷ + 3²⁵⁵⁴ and
  counts only one shift direction per period. Brute force on 6, 12 and 15
  chairs gives 2·3ᵐ. The transcript carries the corrected answer, with a
  comment, as the (สสวท) transcripts do for teacher's-manual errors.
- Twelve knowledge units and twelve original sets, checked in
  `test_math_olympiad_posn_national_2554.py`. The bank entry is `generated`.
- Registry 3,803 sets; enrichment count 346.
- `test_per_set` caught two choice-length cues, and both sets were reworked:
  - a "∅" answer was always the shortest choice, so item 10 became a count
    of the (a, b) pairs that admit a solution;
  - a reduced N/4 answer was the shortest choice, so item 6 now uses odd N,
    as in the source.
- Remaining POSN maths at `new`: national papers 2547–2553 (7 papers).

### 2026-10-17 — 2553 national paper

- The 2553 national paper (7th TMO) has 16 questions: 10 on day 1 and 6 on
  day 2, with numbering restarting on day 2. The transcript uses two sections,
  and the knowledge units cite `{sheet, section, number}`.
- Answers:
  - day 1, item 1: 55;
  - day 1, item 2: DF is a diameter, = xyz/(2Δ);
  - day 1, item 4: 150°;
  - day 1, item 9: −1/2;
  - day 1, item 10: p = 7;
  - day 2, item 5: f ≡ 1005/2.
- Sixteen knowledge units and sixteen original sets, checked in
  `test_math_olympiad_posn_national_2553.py`. That file includes a
  Greenwood–Gleason colouring of K16, which shows R(3,3,3) = 17 is needed in
  the day 2, item 2 argument. The bank entry is `generated`.
- Set modules must register at least one set (`test_sets_layout`), so a shared
  helper module in `olympiad/` is not allowed; helpers are inlined.
- Open (sketched only):
  - day 1, item 6: proof that f is even;
  - day 2, item 4: the altitude inequality;
  - day 2, item 5: uniqueness in the plane.
- Registry 3,819 sets; enrichment count 362.
- Remaining POSN maths at `new`: national papers 2547–2552 (6 papers).

### 2026-10-17 — 2552 national paper

- The 2552 national paper (6th TMO) has 16 questions over two days, laid out
  like 2553. 9 have answers:
  - day 1, item 1: 2;
  - day 1, item 2: (n − k)2ᵏ⁻¹;
  - day 1, item 3: 393215;
  - day 1, item 4: 3/20;
  - day 1, item 5: x + 1;
  - day 1, item 6: 2(c − b)/(a + b + c);
  - day 1, item 9: √((4 − √3)/13);
  - day 2, item 2: no such f;
  - day 2, item 6: three polynomials.
- Sixteen knowledge units and sixteen original sets, checked in
  `test_math_olympiad_posn_national_2552.py`. The bank entry is `generated`.
- Open (sketched only):
  - day 1, item 5: uniqueness beyond linear f;
  - day 2, item 3: the "only if" direction;
  - day 2, item 5: the Zarankiewicz and pigeonhole argument;
  - day 2, item 6: the degree bound.
- Registry 3,835 sets; enrichment count 378.
- Remaining POSN maths at `new`: national papers 2547–2551 (5 papers).

### 2026-10-17 — 2551 national paper

- The 2551 national paper (5th TMO) has 16 questions over two days. 8 have
  answers:
  - day 1, item 1: cos θ = 3√3/√31;
  - day 1, item 2: 8/3, assuming BD > DC (the statement is symmetric in B and C);
  - day 1, item 3: x = 2, 5;
  - day 1, item 7: 87;
  - day 1, item 9: 3¹⁰;
  - day 1, item 10: 993;
  - day 2, item 2: N = 130;
  - day 2, item 5: (m(m − 1) + n(n − 1))/(m + n).
- Sixteen knowledge units and sixteen original sets, checked in
  `test_math_olympiad_posn_national_2551.py`. That file includes a full
  coordinate construction of the day 2, item 1 rhombus. The bank entry is
  `generated`.
- Open (sketched only):
  - day 2, item 1: the synthetic proof that ND ∥ PA;
  - day 2, item 6: extending the equation from x²y³ > 2008 to all x, y.
- Registry 3,851 sets; enrichment count 394.

### 2026-10-17 — 2550 national paper

- The 2550 national paper (4th TMO) has 24 questions over two days: 18
  short answers on day 1 and six proofs on day 2. The PDF has no text layer
  and no answer pages, so every answer was derived and checked by computer.
  20 have answers, including:
  - day 1, item 2: √10;
  - day 1, item 5: 2∛2;
  - day 1, item 10: n = 10;
  - day 1, item 14: C(8085, 169);
  - day 1, item 15: 225;
  - day 1, item 18: 1273;
  - day 2, item 1: f constant;
  - day 2, item 4: p = 3, 7.
- 24 knowledge units and 24 original sets, checked in
  `test_math_olympiad_posn_national_2550.py`. The bank entry is
  `generated`.
- Open (sketched only):
  - day 2, item 3: the angle chase that makes A, M, N, D concyclic.
- Registry 3,875 sets; enrichment count 418.

### 2026-10-17 — 2549 national paper

- The 2549 national paper (3rd TMO) has 24 questions over two days: 18
  short answers on day 1 and six proofs on day 2. The text layer drops the
  mathematics and there are no answer pages, so every answer was derived
  and checked by computer. 18 have answers, including:
  - day 1, item 4: 1/√5;
  - day 1, item 5: 118;
  - day 1, item 8: −37;
  - day 1, item 12: 14;
  - day 1, item 13: 781;
  - day 1, item 14: 1274;
  - day 1, item 17: 16.
- 24 knowledge units and 24 original sets, checked in
  `test_math_olympiad_posn_national_2549.py`. Day 2, item 4 (the 4 × 7
  foursome) has a written case proof and an exhaustive search; 4 × 6 can
  avoid one. Day 2, item 5 is settled by the witness m = 1, n = 45. The
  bank entry is `generated`.
- Open: none.
- Registry 3,899 sets; enrichment count 442.

### 2026-10-17 — 2548 national paper

- The 2548 national paper (2nd TMO) has 27 questions over two days: 21
  short answers on day 1 and six items on day 2. The text layer drops the
  mathematics and there are no answer pages, so every answer was derived and
  checked by computer. 23 have answers, including:
  - day 1, item 1: √6 − 2;
  - day 1, item 6: 1701;
  - day 1, item 9: 4050;
  - day 1, item 13: k = 181;
  - day 1, item 17: 23/233;
  - day 1, item 18: 1275/2;
  - day 1, item 20: √6/6;
  - day 2, item 5: 2⁴⁹.
- 27 knowledge units and 27 original sets, checked in
  `test_math_olympiad_posn_national_2548.py`. Day 2, item 3 records an
  explicit f with f(f(n)) = 2n, which the tests check directly. The bank
  entry is `generated`.
- Open: none.
- Registry 3,926 sets; enrichment count 469.

### 2026-10-17 — 2547 national paper

- The 2547 national paper (1st TMO) has 27 questions over two days: 21
  short answers on day 1 and six items on day 2. The text layer drops the
  mathematics and there are no answer pages, so every answer was derived
  and checked by computer. 25 have answers, including:
  - day 1, item 1: 5√6/18;
  - day 1, item 3: x³ − 74x² − 89x − 27;
  - day 1, item 11: 4620;
  - day 1, item 13: 668;
  - day 1, item 16: 536;
  - day 1, item 21: 8;
  - day 2, item 1: 35°;
  - day 2, item 3: 951;
  - day 2, item 5: p = 2.
- Day 1, item 2 has no real solution as printed (the bank note proves it).
  Its answer 3 is only a formal value, and its set uses the consistent sign.
- 27 knowledge units and 27 original sets, checked in
  `test_math_olympiad_posn_national_2547.py`. The bank entry is
  `generated`.
- Open: none.
- Registry 3,953 sets; enrichment count 496.
- Remaining POSN maths at `new`: none. `bank status` for `สอวน_math` now
  shows 18 `generated`, 7 `green` and 1 `ignored`.

### 2026-10-17 — national papers to `green`

- A national paper reaches `green` once it has its own package under
  `otk/sheets/`. Each question gets a solver (`PARAMS`, `ANSWER`, `solve`,
  an independent `check`, ≥ 3 `VARIANTS`) that `sheetpipe verify` passes.
- **Generators.** Each item's generator is the olympiad set already built from
  that question, not a second per-paper module. `test_sheetpipe.py` lists
  these sheets in `SHARED_GENERATORS` and checks that each `adapted` set's
  provenance cites the paper. The 2563–2567 papers' sets are declared
  `original`, so they are accepted without a citation.
- **Numbering.** Day 2 restarts at 1, so its six items are stored after day 1:
  q22–q27 for a 21-item day 1.
- **Proof items.** The solver computes the quantity the proof establishes, and
  the item's `note` says so.
- **2547 (`posnnat2547_math`).** 27/27 green. `bank scan` moved the record to
  `green`.
- **All national papers green.** 2547–2557 and 2562–2567 each have a
  `posnnat25YY_math` package, every solver verified. Together they hold 254
  solvers; `bank scan` moved every record to `green`.
  - 2563, 2564, 2566 and 2567 had no transcript. They were transcribed from the
    renders into the bank's `_transcribed/`. Fetch their PDFs with
    `sheetpipe bank fetch`; a plain `git lfs pull` fetches nothing, because the
    bank's `.lfsconfig` excludes PDFs.
- **Checks that caught real errors.**
  - The 2556 item 6 check found that for even k, ±sign(x)|x|ᵏ also solves the
    equation. The `power_sum_functional` helper was fixed; draws are unchanged.
  - The 2557 item 6 check found the extra prime 67 for (α, β) = (13, 52). The
    solver now searches both divisibility cases to a proven bound.
  - The 2566 item 5 boundary showed up only when the check tested the circle
    centres directly. Sampled chords missed it.
- **Still `generated`: `posn1-69` (2569 first round).** Its digest says the
  extracts and figures stay private, and the paper forbids publication without
  POSN's permission. A sheet package would publish its text and figure crops,
  so it waits for the maintainer.
- Review: the `ignored` index entries for the non-maths สอวน. folders (see
  the 2562 entry) were dropped from this branch to keep it to the maths
  papers. A later `bank scan` adds them back in a change of their own.

### 2026-10-17 — first POSN physics paper, 2560 camp selection

- Reviewed every exercise page of the 11-page PDF and all six automatic
  figure crops. The running-number extractor found only the 20 MCQs and
  merged the ten written items into item 20; the private transcript correctly
  preserves both sections and converts to 30/30 answered digest items.
- Added 30 solver modules with independent checks and 90 changed-constant
  cases, 30 seeded generators, 30 physics knowledge units, supplemental
  curriculum filing, stage metadata, provenance, diagnostic mistake names,
  golden draws, and source/generator regression checks. Knowledge validation
  reports zero problems, coverage is 30/30, and no knowledge gaps remain.
- Recorded four source caveats: item 2 specifies too little curvature data
  for total acceleration; item 5 determines average rather than instantaneous
  contact force; item 20 has both upright and inverted self-image answers
  (30/7 cm and 12 cm); written item 10 needs the screen displacement frame
  stated explicitly. Generated wording resolves each caveat.
- Source text and the full transcript stay in the private bank. The public
  sheet records source citations, paraphrases, parameter readings, and
  diagram notes. No static source crop is attached: labels vary, and crops
  for extracted items 9 and 20 actually contain later questions. Generated
  questions supply explicit geometry or graph coordinates instead.
- Targeted batches: wave 1, 3,878 passed; wave 2, 3,998 passed; wave 3,
  4,172 passed and one choice-length failure, corrected for the full run.
  The full suite ran **once**, after all 30 items were digested: 28,950 passed,
  2 skipped, 30 failed in 30m25s. Of the failures, 29 were new fingerprints
  captured before diagnostic names were added (the fingerprint includes
  those names); the other was the legacy electricity-topic test's cohort
  exclusion. Refreshed only the 30 new keys and added the explicit new cohort
  to that legacy assertion. Existing fingerprints are byte-for-byte unchanged.
  Focused repairs and regression checks: **4,277 passed**; Ruff clean.
  No second full run was performed. The same focused batch also verifies the
  final distractor formulas and printed Part 2 provenance numbering.

### 2026-10-17 — POSN physics 2561 camp selection

- Reviewed the 14-page paper and all 14 automatic figure crops. The extractor
  merges the ten restarted written questions into MC item 20, and its crop
  for that item actually belongs to written question 2. A private hand
  transcript preserves all 30 numbered items and answers; conversion yields
  30/30 answered digest items.
- Added 30 solver modules, each independently checked at the source data and
  three changed-constant cases, plus 30 seeded generators. All 30 items are
  claimed by 29 knowledge units (the two pulley items share one unit).
  Knowledge validation reports zero problems and no generator gaps.
- Explicit generated assumptions resolve source ambiguities: the table/pulley
  speed is restricted to travel on the table, the balloon starts from rest,
  and both door hinges have upward vertical components. The other source
  hinge branch also satisfies equilibrium and is tested separately. Fluid
  labels, circuit connections, graph coordinates, and torque arms are stated
  directly; variable source figures are not attached as static crops.
- The beam-expander source includes a ray drawing and a numerical separation.
  Its checker traces three rays, verifies parallel output and the beam-width
  ratio, and independently finds the lens separation. The generator practises
  the afocal separation condition.
- Targeted waves: 4,383 passed; 4,523 passed; 4,664 passed with one test-helper
  failure parsing negative TeX fractions. Corrected the parser; its focused
  regression passes. All 3,779 existing golden records remain unchanged.
- The full suite ran once, after all 30 items were digested: **29,421 passed,
  2 skipped in 24m57s**. Ruff is clean; source transcripts and full-text digests
  remain in the private bank.

### 2026-10-17 — POSN physics 2562 camp selection

- Reviewed exercise pages 2–10 of the 13-page paper and all 23 automatic
  crops. The paper declares 26 questions: 15 MC, ten short answers, one worked
  problem; pages 11–13 are answer forms. Crops for items 1 and 2 are fragments
  of item 4's choices, and item 26's crop is an answer form. No crop is shipped;
  the generators state geometry, polarity, angle conventions, and topology.
- Added 26 solvers with independent derivations and 78 changed-constant cases,
  plus 26 seeded generators. Every converted item is claimed; the existing
  signed circuit procedure covers item 13, and 25 knowledge units are new.
  Knowledge validation reports zero problems and no generator gaps.
- Source caveats are explicit in generated wording: item 3 gives only a
  necessary siphon-height bound; item 7 requires steady conduction; item 14
  starts with DC steady charging; item 19 uses the limiting release from nearly
  vertical; item 24 needs small-angle motion for the intended half-period.
  Finite-amplitude pendulum timing is not fixed by the source as printed.
- The simultaneous three-disc impact verifies and generates the ordered pair
  of both requested outgoing speeds, including momentum, kinetic energy, and
  restitution checks. Ring-field choices retain exact reduced radicals.
- Targeted waves: 4,394 passed; 4,522 passed; 4,636 passed.
- The full suite ran once, after all 26 items were digested: **29,796 passed,
  2 skipped in 20m08s**. Ruff is clean; full source text and the verified
  transcript remain in the private bank.

### 2026-10-19 — POSN physics 2564 camp selection

- The 11-page PDF is a scan (no text layer): page 1 is the cover, pages 2–10
  the questions, page 11 the answer form. There is no answer key. A private
  hand transcript from page renders converts to 30/30 answered digest items;
  item 26's battery polarities were read from a 300 dpi crop.
- Every answer was derived, checked symbolically in SymPy, and then given a
  solver with an independently written check (time-stepping, Simpson
  quadrature, Biot–Savart and Coulomb element sums, ray tracing in
  coordinates, bisection on the original equations). `sheetpipe verify`:
  30/30 green, 90 variant runs, none without an independent check.
- Source readings made explicit in generated wording: item 6 treats the ball
  as a point with full buoyancy to the surface; item 21's θ is the incidence
  angle at the second face; item 27's x is the perpendicular distance between
  the leaving ray and the incident line, and needs μ sinθ < 1; item 28 names
  each body's mass m, which the source leaves unnamed. Items 1, 5 and 16 ask
  a computed quantity that follows from the printed condition (relative
  acceleration, greatest extension, least energy); item 4 asks e for given
  masses; item 30 generates the ordered pair (tanθ, u²).
- Fraction display: `otk.kit.answer_choices.show` rounds to two decimals, and
  four earlier sets printed a wrong number in their stems: `posn2562_q04`
  (a/A = 1/3 as 0.33), `posn2562_q20` (μ = 5/12 as 0.42), `posn2560_q07`
  (40/3 N as 13.33 N) and `posn2562_q08` (α = 3×10⁻⁵ as 0). The new
  `answer_choices.exact` never rounds (short decimal, k×10⁻ⁿ, or a/b); the
  2560, 2562 and 2564 physics files use it. Only those four sets' golden
  draws changed (maintainer-approved); `test_exact_stem_numbers.py` guards them.
- Targeted run: 18,332 passed, 4 skipped (golden draws, curriculum, stages,
  layout, characterization, sheetpipe, choice counts, answer length, the
  sheet's own tests); `test_per_set` for the 30 keys: 60 passed; Ruff clean.
- The full suite ran once, after all 30 items were digested: **33,240 passed,
  13 skipped in 12m23s**.

### 2026-10-19 — POSN physics 2565 camp selection

- 12-page scan (no text layer, no answer key): cover, questions on pages
  2–11, answer form on page 12. A private hand transcript converts to 30/30
  answered digest items. Item 2's battery polarities and item 11's arcs were
  read from 250 dpi crops: all four emfs face the same way, and both arcs are
  half circles with the same circulation joined by radial leads.
- Every answer was derived and given a solver with an independently written
  check (KCL bisection, Gauss-law integration, catenary, paraxial ray trace
  through lens and mirror, Biot–Savart sums, velocity-Verlet orbit, time-stepped
  slides and pendulum). Four first-draft checks disagreed with their solvers;
  each was a fault in the check, not the answer, and was rewritten.
  `sheetpipe verify`: 30/30 green, 90 variant runs.
- Readings made explicit: item 9's centre offset equals the radius; item 19
  ignores added mass; item 27 is the first-order aim correction for a target at
  launch height; item 29 assumes thin spokes and entry just after a spoke.
  Generalized items: 1 (m^a v^b in the exponent), 2 (any emfs), 3 (+pQ, −sQ),
  13 (any of the five heating-curve processes), 22 (mixtures of monatomic and
  diatomic gas).
- `test_per_set` flagged three shortest-choice cues (items 12, 23, 28: an
  integer or plain decimal among fractions and powers of ten). The generators
  now draw values that put the answer in the same form as its distractors.
- Targeted run: 18,666 passed, 4 skipped; `test_per_set` for the 30 keys: 60
  passed; the sheet's own tests: 64 passed; Ruff clean.
- The full suite ran once, after all 30 items were digested: **33,681 passed,
  13 skipped in 10m09s**.

### 2026-10-19 — POSN physics 2566 camp selection

- 12-page PDF with a text layer but every formula and figure as a picture;
  the text runs out of order, so the transcript comes from page renders. The
  cover declares 28 questions: 1–20 four-choice, 21–27 short answer, 28 worked.
  No answer key; conversion yields 28/28 answered digest items.
- Each answer has a solver with an independently written check (rigid-body
  slicing, time-domain splat impulse, golden-section peak search, isothermal
  column integration, Gauss–Seidel network relaxation, RC circuit simulation,
  paraxial ray trace through a swapped meniscus, torque bisection). `sheetpipe
  verify`: 28/28 green, 84 variant runs.
- Readings made explicit: item 4 uses the splat model (stopping time 2r/v);
  item 10's still strand runs from A to the fold; item 13's starred capacitor
  is in parallel with the lower resistor, so its charge rises then decays;
  item 17's lens B is a diverging meniscus with its R₂ surface first; item 19's
  six resistors join four nodes pairwise. The four graph items become numeric
  (5: peak speed; 9: ψ at given x, t; 12: field-peak distance) or a concept
  choice whose solver is checked by simulation (13).
- Generalized items: 2 (support position), 8 (unequal branches), 11 (brine),
  16 (incidence angle), 19 (six arbitrary resistors), 25 (final angle).
- Targeted run: 18,975 passed, 4 skipped; `test_per_set` for the 28 keys: 58
  passed; the sheet's own tests: 60 passed; Ruff clean.
- The full suite ran once, after all 28 items were digested: **34,082 passed,
  13 skipped in 10m01s**.

### 2026-10-19 — POSN physics 2567 camp selection

- 10-page PDF, formulas and figures as pictures; the cover declares 16
  questions (1–15 short answer, 16 worked) and gives Coulomb's and the
  Biot–Savart law and ln 10 ≈ 2.303. No answer key; conversion yields 16/16
  answered digest items.
- Readings from 300–600 dpi crops: item 7's plates 1 and 4 share the negative
  terminal and 2 and 3 the positive one, so only the outer two gaps hold
  charge (C = 2ε₀A/d); in item 9 the inner loop runs counter-clockwise and the
  outer loop clockwise, B = (μ₀I/2)(1/R₁ − 1/R₂) out of the page.
- Each answer has a solver with an independently written check (time-stepped
  slides and flights, Cramer's rule, a double Biot–Savart sum for the loop
  force, Gauss-law plate charges, RC simulation, direction-vector rotation for
  the raindrop, Gauss–Seidel ladder). `sheetpipe verify`: 16/16 green, 48
  variant runs. Item 11's check confirms the ln N + 0.577 estimate against the
  exact harmonic sum to 0.5%.
- Generalized items: 1 (free-fall depth), 3 (energy fraction), 5 (current
  sense, signed force), 7 (any plate pattern), 9 (loop senses), 11 (N = 10^k),
  15 (T₁ and K/l), 16 (ladder values and node).
- Targeted run: 19,131 passed, 4 skipped; `test_per_set` for the 16 keys: 46
  passed; the sheet's own tests: 35 passed; Ruff clean.
- The full suite ran once, after all 16 items were digested: **34,314 passed,
  13 skipped in 10m54s**.

### 2026-10-19 — POSN physics 2568 camp selection

- 9-page PDF, formulas and figures as pictures; 25 short-answer questions,
  Coulomb's and the Biot–Savart law given, no answer key. Conversion yields
  25/25 answered digest items.
- Readings: item 1's angles are measured from the vertical; item 14's object
  runs from 2.0f (A) to 1.5f (B); item 24 neglects the outlet's kinetic head
  (Poiseuille flow driven by ρgh); item 25's two straight wires are
  semi-infinite and end on the line through O, and all three parts of the
  path add at O.
- Each answer has a solver with an independently written check (time-stepped
  flights, slides and spring collision, ring element sums for E and moving
  charges for B, 1-D finite-volume heat relaxation, paraxial trace through
  the afocal pair, a direct sum of 1/i² to 200,000 terms, virtual work for
  the plate force, vector-summed three-body forces, the Poiseuille velocity
  profile integrated over the section, a Biot–Savart sum along the hairpin).
  `sheetpipe verify`: 25/25 green, 75 variant runs.
- Generalized items: 1 (launch and A directions), 2 (line-of-centres angle),
  10 (bar lengths and areas), 13 (focal ratio), 14 (object ends), 15 (δr/δl
  ratio), 16 (emf from R, C, q, i), 20 (exact π² form), 21 (six planets),
  22 (period scaling).
- Targeted run: 19,431 passed, 4 skipped; `test_per_set` for the 25 keys: 55
  passed; the sheet's own tests: 55 passed; Ruff clean.
- The full suite ran once, after all 25 items were digested: **34,674 passed,
  13 skipped in 11m53s**.

### 2026-10-19 — POSN physics 2569 camp selection

- 15-page PDF, formulas and figures as pictures. Part 1 has 10 questions with
  eight choices each; Part 2 has 20 short answers and restarts at 1. The
  transcript uses section headings, so conversion numbers them 1–30 (30/30
  answered); `sheet.json` sources keep the printed "ตอนที่ 2 ข้อ k".
- Readings: MC2 is the small-amplitude period with the peg at l/2; MC6 assumes
  three unrelated values (17 combinations); Part 2 item 5's hole touches the
  rim and passes through O; item 12's form asks a percentage, 100·C₁/(C₁+C₂);
  item 18 assumes m runs onto the floor without loss; item 20's second lens
  images the first lens's virtual focus.
- Each answer has a solver with an independently written check (bisection on
  conservation laws, time-stepped pendulum with peg and terminal fall, ring
  element sums, a recursive series–parallel enumeration for MC6, grid
  integration of the holed disc, catenary, torque bisection, a simulated
  projectile for the receding condition, paraxial ray traces). `sheetpipe
  verify`: 30/30 green, 90 variant runs. MC6's generator draws actual values,
  so coinciding combinations (e.g. 1, 2, 3 → 16) are counted exactly.
- Targeted run: 19,776 passed, 4 skipped; `test_per_set` for the 30 keys: 30
  passed; the sheet's own tests: 65 passed; Ruff clean.
- The full suite ran once, after all 30 items were digested: **35,104 passed,
  13 skipped in 14m08s**.

### 2026-10-19 — TPhO 1 (2545) national physics olympiad

- Folder of four PDFs, all with text layers: theory in Thai and English, the
  official theory solution, and the experimental paper. The English theory
  paper is the digested source (cleaner text; generated wording is Thai);
  the Thai theory paper and the solution are indexed `ignored` with notes.
- 17 items: theory I.1–I.5 (I.2 in two parts), II.a–e (hoop rolling on a rod),
  III.a–c (magnetic pump), and the experiment's theory parts (Newton's cooling
  law solved and fitted; the Airy dark-ring wavelength) with synthetic data.
  Every answer was re-derived and agrees with the official solution, whose
  III.c data line misprints B = 0.1 T while its arithmetic uses 1.0 T (13.8 W).
- Independent checks include a two-mass spring simulation, a shoelace flux
  for the tilted rod, time-stepped magnetic drag and rolling in the bowl,
  rolling-contact geometry and a mass-element KE sum for the hoop, and root
  finding for the cooling constant. `sheetpipe verify`: 17/17 green, 51 runs.
- Targeted run: 19,941 passed, 4 skipped; `test_per_set` for the 17 keys: 17
  passed; the sheet's own tests: 38 passed; Ruff clean.
- The full suite ran once, after all 17 items were digested: **35,351 passed,
  13 skipped in 11m20s**.

### 2026-10-20 — TPhO 2 (2546) national physics olympiad

- Folder of eleven PDFs: the combined theory paper (three problems) and its
  combined marking scheme, the same split per problem, and the combined
  experimental paper with its two labs split out. The two combined papers are
  the digested sources; the nine copies and marking schemes are `ignored` with
  notes.
- 21 items: 1.1 (v and V), 1.2 (first-order correction), 1.3 (detach angle,
  a choice item), 2.1–2.5 (fuse heating, loss and melting), 3.1–3.5, 3.7, 3.8
  (uniformly charged ball with point charges), and the labs' theory parts:
  rms V_C and C from the 1/V_C² against R² line; I from a bifilar period, the
  cavity shape and the cylinder radius. The sketches 2.6 and 3.6, the
  measurement 1.3 and the error discussion 2.3 have no generator but are
  claimed by their units. Every answer agrees with the marking scheme (2.2:
  0.694 °C/s, 0.70 in the scheme).
- Hanging 2.2(ข) turns the cube about an axis perpendicular to the cylinder,
  which reproduces the paper's I₂ = ρa⁵/6 − πρa³b²/12 − πρab⁴/4.
- Independent checks include RK4 of the Lagrangian for the sliding mass, a
  Newton solve of momentum and energy, the cylinder's maximum speed as the
  detach point, Coulomb quadrature over shells, field integration from
  infinity, complex impedance, and the exact bifilar geometry.
  `sheetpipe verify`: 21/21 green, 63 runs.
- Items 6, 7, 8 and 19 answer to three significant figures (their exact
  forms were fractions over π² with seven-digit terms); stems stay exact.
  Draws whose choices coincide are redrawn.
- Targeted run: `test_per_set` for the 21 keys passed; registry-wide and
  sheetpipe tests passed after recording `str(ANSWER)` in `sheet.json`; the
  sheet's own tests: 46 passed; Ruff clean.
- Full suite: **35,654 passed, 13 skipped in 12m22s**.

### 2026-10-20 — TPhO 3 (2547) national physics olympiad

- Folder of seven PDFs: the theory paper with its marking scheme bound in
  (11 pages), the same split per problem, and the combined experimental paper
  with its two labs split out. The combined theory paper and the combined
  experiment are the digested sources; the five copies are `ignored` with
  notes.
- 15 items: 1(a), 1(b), 1(e), 1(g) (mass pulled by a string over a pulley,
  with and without the pulley's inertia), 2.1 (rod on two springs), 2.2(a),
  2.2(b) (cue ball sliding to rolling), 2.3 (square loop on rails: the two
  sides are parallel cells with internal resistance r), 3(a), 3(b), 3(c),
  3(e) (echoes from a moving reflector; 3(e) is a choice item), and the labs'
  theory parts: I about the centre of mass of a physical pendulum, V_R/V_L of
  an RL circuit, L from the (V_L/V_R)² against 1/R² line. Parts 1(c), 1(d),
  1(f) and 3(d) are steps or limits of other items, claimed by their units.
  Every answer agrees with the bound marking scheme.
- Independent checks include finite differences of the string geometry,
  free-body torque on the pulley, a time-stepped rod with exact spring
  torque, a stepped slide-to-roll, a nodal-analysis loop circuit, event
  simulation of pulse reflections, and phasors. `sheetpipe verify`: 15/15
  green, 45 runs.
- Targeted run: 20,318 passed, 4 skipped; `test_per_set` for the 15 keys: 15
  passed; the sheet's own tests: 34 passed; Ruff clean.
- Full suite: **35,873 passed, 13 skipped in 11m01s**. (A first run started
  in the same batch as the bank commit ran from the bank directory and
  collected nothing; the full suite must run alone.)

### 2026-10-20 — TPhO 4 (2548) national physics olympiad

- Folder of four PDFs: the theory paper, its marking scheme, the two bound
  together (15 pages), and both experimental papers in one file (misspelt
  `thpo_4_exp.pdf`). The bound theory file and the experiments are the
  digested sources; the separate theory and scheme files are `ignored`.
- 19 items: 1.1 (two velocities), 1.2, 1.3 (best intermediate mass and the
  largest fraction it passes on), 1.4 (collisions to halve the energy), 2.1
  (assembly work, adapted to rectangles with whole-number sides and
  diagonal), 2.2–2.5 (proton square: centre potential, positron energy on
  the axis, launch speed over the numerical barrier, small-oscillation ω),
  3.1–3.5 (air between discs: speed, gauge pressure, lift, jet force,
  largest mass), and the labs' theory: κε₀/d from a foil capacitor's
  current, κ of the transparency, λ from a laser reflected off a steel
  ruler.
- Marking-scheme error: 1.4's n ≈ M/(8m) linearises (1 − 2m/M)^(2n) where
  4nm/M = 1/2 is not small. The scheme's own exact line,
  n = −ln 2/(2 ln((M − m)/(M + m))) ≈ (M/m) ln 2/4, is used (about 39% more
  collisions); M/(8m) is the named mistake `collision_count_linearised`.
- Independent checks include centre-of-mass reversal and the
  momentum–energy quadratic, golden-section search for the best mass,
  collision-by-collision counting, a potential grid search, a 45° curvature
  for ω, the radial Euler equation and ring sums for the discs, and
  arctangent angles for the laser. `sheetpipe verify`: 19/19 green, 57 runs.
- Item 18 failed the length-cue rule (a plain κ beside slips in scientific
  notation); one slip became the inverted ratio 1/κ.
- Targeted run: 20,539 passed, 4 skipped; `test_per_set` for the 19 keys
  passed after that change; the sheet's own tests: 41 passed; Ruff clean.
- Full suite: **36,147 passed, 13 skipped in 11m09s**.

### 2026-10-20 — TPhO 5 (2549) national physics olympiad

- One 16-page PDF holds the theory paper (pages 1–5), its marking scheme
  (6–12) and the experimental paper (13–16); transcribed as 18 parts.
- 14 items: 1.1 (focus of a convex–concave pair), 1.2 (least friction to
  roll, adapted to a cylinder, sphere or hoop), 1.3 (least height for a
  loop; normal force level with its centre), 2(a)–(c) (diving-bell caisson:
  river depth, extra air, least tank mass), 3(a)–(d) (Thomson atom: ω for
  one electron, radius from a spectral line, two-electron spacing and
  frequency), and the labs: prism index at minimum deviation, a steelyard
  reading, specific gravity by Archimedes. Lab procedure and measurement
  parts are claimed by their units.
- Marking-scheme discrepancy: 3(b) prints R ~ 0.28 nm for 656 nm; its formula
  with the paper's constants gives 0.313 nm (checked by bisection on the
  emitted wavelength); a test pins it.
- Independent checks include ray-transfer matrices, a slip bisection, energy
  with explicit rotation, Boyle's-law bisection on the fill, a time-stepped
  Thomson oscillator, a numerical two-electron stiffness, and a prism ray
  trace for minimum deviation. `sheetpipe verify`: 14/14 green, 42 runs.
- Targeted run: 20,689 passed, 4 skipped; `test_per_set` for the 14 keys
  passed; the sheet's own tests: 32 passed; Ruff clean.
- Full suite: **36,352 passed, 13 skipped in 11m44s**.

### 2026-10-20 — TPhO 6 (2550) national physics olympiad

- Folder of six PDFs: the theory paper, its marking scheme, the two bound
  together (24 pages), and the experimental papers both combined and split.
  The bound theory file and the combined experiments are the digested
  sources; the four copies are `ignored` with notes.
- 16 items: 1.1.1 (bar lengths from equal sound travel times, adapted ratios;
  1.1.2's zero phase difference is claimed by the unit), 1.2 (plano-convex
  radius and the internal-reflection image), 1.3 (adiabatic piston drop,
  adapted compression ratio), 2.1–2.3.2 (sliding and spinning rod emf, the
  spoked wheel's current and terminal speed), 3.1–3.4 (roller and block on
  an incline: least and greatest holding force, acceleration with a hanging
  mass, μ_s for rolling), and the labs: thermistor B, spring constant and
  effective mass from the T²–M line, beam mass on a spring. Every answer
  agrees with the marking scheme.
- Independent checks include exact Snell ray traces through the lens and
  its inner reflection, an adiabatic work integral, the swept-flux route,
  a time-stepped wheel (sized to its time constant after a first run
  stopped short), friction-limit bisections, an energy route for the
  rolling system, and bisections on B, k and M. `sheetpipe verify`: 16/16
  green, 48 runs.
- Targeted run: 20,873 passed, 4 skipped; `test_per_set` for the 16 keys
  passed; the sheet's own tests: 35 passed; Ruff clean.
- Full suite: **36,584 passed, 13 skipped in 12m02s**.

### 2026-10-20 — TPhO 7 (2551) national physics olympiad

- Folder of eleven PDFs: the theory paper, its 23-page marking scheme, both
  split per problem, and the experimental papers combined and split. The
  theory paper and the combined experiments are the digested sources; the
  nine others are `ignored` with notes.
- 15 items: 1.1.2 (slit shift when liquid fills the mirror-lens, L' =
  R/(2n − 1)), 1.2.2–1.2.3 (drop deviation and the minimum-deviation
  incidence), 2.1 and 2.3–2.5 (a charge through a uniformly charged ball:
  exit speed, work inside, centre speed, centre-to-surface time), 3.1–3.3
  (wedge, block and pulley: held wedge, cut string, intact string with the
  wedge free; masses adapted), and the labs: P_atm from the 1/L–h line
  (asked in kPa so the answer is not the only number in scientific
  notation), and a potentiometer emf. Steps 1.1.1, 1.2.1, 2.2, 3.3.2 and
  3.3.3 are claimed by their units; the drop items join the existing
  `raindrop-deviation` unit. Every answer agrees with the marking scheme.
- Independent checks include a vector ray trace through the drop, RK4 runs
  through the charged ball, an energy route for the held wedge, and a
  Lagrangian for the free wedge against the paper's four force equations.
  `sheetpipe verify`: 15/15 green, 45 runs.
- Targeted run: 21,043 passed, 4 skipped; `test_per_set` for the 15 keys
  passed; the sheet's own tests: 33 passed; Ruff clean.
- Full suite: **36,804 passed, 13 skipped in 11m08s**.

### 2026-10-20 — TPhO 8 (2552) national physics olympiad

- Folder of eleven PDFs laid out like TPhO 7: the theory paper and the
  combined experiments are the digested sources; the separate solution and
  the per-problem and per-lab copies are `ignored` with notes.
- 16 items: 1.1–1.4 (leaking gas tank, moving object's image, electron
  leaving a triangular field parallel to x, charged ball through two
  regions), 2.1–2.3 (stacked elastic balls: height multiple for a general
  m/M, the light ball's speed, time and height of the second collision),
  3.1–3.4 (plate force, spring constant, oscillation ω, the d ≥ D/3 limit),
  and the labs: the square coil's axial field, the Hall sensor's
  sensitivity, a disc magnet's surface field, g from a rod pendulum.
- Marking-scheme error: 2.3 prints the second collision at 0.82 m; its own
  equations (4)–(5) at t = 0.224 s give 0.90 m (an event simulation
  agrees, and a test pins it). The time, 0.48 s, is right. The generator
  keeps to the case the scheme solves (the light ball reaches the ceiling;
  the heavy ball is still in flight).
- Independent checks include a wall-force sum, a chief-ray image, a
  bisection on the exit point, an event simulation of the stacked balls, an
  energy route for the plate force, a bisection on the stable stretch, a
  Biot–Savart sum for the square coil, and a compound-pendulum bisection.
  `sheetpipe verify`: 16/16 green, 48 runs.
- Targeted run: 21,228 passed, 4 skipped; `test_per_set` for the 16 keys
  passed; the sheet's own tests: 36 passed; Ruff clean.
- Full suite: **37,038 passed, 13 skipped in 11m38s**.

### 2026-10-20 — TPhO 9 (2553) national physics olympiad

- Folder of six PDFs laid out like TPhO 6: the bound theory-with-solution
  file (19 pages) and the combined experiments are the digested sources;
  the four copies are `ignored` with notes.
- 14 items: 1.1–1.4 (a light block shuttling between a heavy block and a
  wall: v1, the second and third meeting points, the closest approach
  ℓ₀√(m/M)), 2.1–2.4 (twin pistons on helium: pressure, rise on warming,
  restoring force, period), 3.1 (voltage-doubler table rows, a choice
  item), 3.2.3 (double-star separation and the first vanishing slit
  spacing; 3.2.1–3.2.2 are its steps), and the labs: Brewster angle, a
  syrup's index from its Brewster angle, the seiche period of student 3's
  model (the other students' models are the named mistakes). Every answer
  agrees with the bound solution.
- Independent checks include an exact collision-by-collision simulation
  (which also confirms ℓ₀√(m/M) within 0.2% at M/m = 100), force
  bisections, an exact adiabatic linearisation and a time-stepped piston,
  a time-stepped diode circuit, Fresnel's r_p for the Brewster angle, and
  an energy route for the seiche. `sheetpipe verify`: 14/14 green, 42 runs.
- Targeted run: 21,383 passed, 4 skipped; `test_per_set` for the 14 keys
  passed; the sheet's own tests: 31 passed; Ruff clean.
- Full suite: **37,243 passed, 13 skipped in 11m14s**.

### 2026-10-20 — TPhO 10 (2554) national physics olympiad

- Same six-PDF layout as TPhO 9: the bound theory-with-solution file
  (17 pages) and the combined experiments are the digested sources; the
  four copies are `ignored` with notes.
- 20 items: 1.2–1.6 (a superconducting ring falling onto a magnet: current
  at depth z, the stiffness k, equilibrium z₀, ω, peak current at 2z₀;
  1.1 is a step of 1.2), 2.1–2.6 (two masses on one string turning about
  the vertical: centre of mass, upper tension, the constants A–D as a
  choice item, the small-angle β, and with the middle mass sliding: β and
  L₂/L₁), 3.1–3.7 (a falling water jet: Bernoulli radius, the γ/R pressure,
  the first-order ΔR with 3.3–3.4 as its steps, the break-up distance, the
  drop radius 3R/2), and the labs with synthetic data: one diode's
  threshold from the two directions' thresholds, R from a least-squares
  slope, μ_s from a slope, μ_k from the x_A–x_B slope.
- Scheme slips: 3.6 prints 0.84 m, but t = 0.12 s gives 0.084 m (pinned in
  the test). 3.5's ΔR = 1.34×10⁻⁵ m is its simplified form; the generators
  use the full first-order form (1.32×10⁻⁵ m), and the test pins both.
- Independent checks include an RK4 fall of the ring (ω from turning
  points, peak current from the deepest point), Newton's-law bisections
  for the string angles (the A–D constants recovered by Cramer's rule from
  three solved configurations), a Newton step on the 3.3 relation for ΔR,
  and pressure integrals and time-stepped falls for the jet.
  `sheetpipe verify`: 20/20 green, 60 runs.
- Targeted run: 21,624 passed, 4 skipped; `test_per_set` for the 20 keys
  passed; the sheet's own tests: 45 passed; Ruff clean.
- Full suite: **37,535 passed, 13 skipped in 11m06s**.

### 2026-10-20 — TPhO 11 (2555) national physics olympiad

- Eleven PDFs: the theory paper (4 pages) and its separate solution
  (5 pages), per-problem copies of both, and the labs combined and split.
  The digested sources are `tpho_11_theory.pdf` (answers confirmed against
  `tpho_11_theory_solution.pdf`) and `tpho_11_exp.pdf`; the other nine are
  `ignored` with notes.
- 18 items: 1.1 ก–ค (pinhole image size, with diffraction, best hole
  √(2.44λL)), 1.2 ข (W-tube level H = 2h; 1.2 ก is a sketch), 2 ก–จ (dust
  sticking to a spring oscillator: u₀, loss ½Δmv², loss per cycle
  ΔmE₀/(2m), Δω = ω₀ΔE/E₀, E ∝ ω), 3 ก–จ (charged conducting plate with a
  hole: σ/ε₀, E_r/E = r/d, v_r = erE/(mu) with 3 ค as its step, focus
  3mu²/(2eE)), and the labs with synthetic data: a nut's mass by
  comparison with a battery, a plastic tube's spring constant, k from
  Hooke's law, β₁ from T² against M, and β₂ from the top and bottom turn
  lengths. Every answer agrees with the solution.
- Independent checks include traced extreme rays, a golden-section search
  for the best hole, a pressure bisection, an exact sticking collision
  scaled to first order, dust added in 200,000 small portions (E ∝ ω), a
  finite-disc field, div E = 0 in the hole, time-stepped protons, and
  reverse or Cramer's-rule fits. `sheetpipe verify`: 18/18 green, 54 runs.
- Targeted run: 21,823 passed, 4 skipped; `test_per_set` for the 18 keys
  passed; the sheet's own tests: 40 passed; Ruff clean.
- Full suite: **37,797 passed, 13 skipped in 12m32s**.

### 2026-10-20 — TPhO 12 (2556) national physics olympiad

- Three PDFs: the theory paper, the experimental paper and the
  experiment's solution (`ignored`, used to confirm the lab answers).
  There is **no theory solution**: every theory answer was derived here and
  checked by an independent route; the transcript says so.
- 21 items: 1.1 ก–ค (three hinged rods jerked at the middle: CD's v_y,
  ω = 3u cos θ/(2l), impulse (3/2)mu(1 + sin²θ)), 1.2 ก–จ (meteor: stagnation
  force, deceleration, the constant a in v = u·e^(a·e^(bz)), the brightest
  height, read as the largest power ρv³, and the pressure there), 2 ก–ช
  (gas through a valve into a spring cylinder: P_B, V_B, W_A, W_B, ΔU,
  T_B/T_A = 2γ/(γ + 1)), 3 (rainbow: the bright incidence, primary 42.5°,
  secondary 50.1°; sketches and the dark band are claimed by the units), and
  the lab with synthetic data: μ from the torsion period, the matching
  string length, B_v from τ_max and the inclination.
- Solution slip: the lab's part 5 prints B_v = 0.13 T; its numbers give
  0.133 G = 1.3×10⁻⁵ T (pinned in the test).
- Independent checks include a five-unknown impulse system for the rods,
  Bernoulli integrated along the stagnation line, a Simpson descent of the
  meteor with the brightest point from the ODE's own rate, a parcel-by-parcel
  enthalpy simulation of the valve, golden-section searches on the ray
  deviation, a time-stepped torsion pendulum, and bisections of equation (2).
  `sheetpipe verify`: 21/21 green, 63 runs.
- Process note: a script that set `ANSWER` opened each solver for writing
  before reading it and emptied all 21 files; they were rebuilt from the
  session's own heredocs, the later edits re-applied, and verify re-run.
  Read a file fully before reopening it for writing.
- Targeted run: 22,071 passed, 4 skipped; `test_per_set` for the 21 keys
  passed; the sheet's own tests: 48 passed; Ruff clean.
- Full suite: **38,106 passed, 13 skipped in 11m24s**.

### 2026-10-20 — TPhO 13 (2557) national physics olympiad

- Four PDFs: theory and experiment papers with a solution each (the
  solutions `ignored`, used to confirm every answer; all agree).
- 17 items: 1.1 (wedge fringes: spacing λ/(2n tan θ), expansion
  coefficient from the fringes that pass), 1.2 (passing source: the shift
  heard at closest approach f₀v²/(v² − u²) − f₀, the distance when f₀ is
  heard), 2 (one-wheeled table: stopping distance, the no-tipping limit
  w/(2h), μ from the reversed/forward distance ratio), 3.1 (water hammer:
  ρvu, v = √(B/ρ), the lift vu/g + u²/g), 3.2 (moving dielectric:
  polarisation field and emf vBd(1 − 1/εᵣ)), and the eddy-current lab with
  synthetic data: B of the wheels from V² against a, b and μ from terminal
  speeds, σ = b/Λ and k = Λ/(dD²B²).
- Scheme note: the lab solution's sin θ column corresponds to a 0.75 m
  incline, not the stated 0.70 m; its own v/cos θ and tan θ columns give
  the printed slope 0.366, b = 0.466 kg/s and μ = 0.18 (pinned in a test).
  The generators use the stated 0.70 m with self-consistent data.
- Independent checks include bisected fringe positions and fringe counts,
  retarded-time Doppler from arrival times, a 3 × 3 force-and-torque system
  for the table, a time-stepped falling parcel, a self-consistent
  polarisation bisection, a numerically integrated Faraday-disc emf, and a
  strip-summed disc for Λ. `sheetpipe verify`: 17/17 green, 51 runs.
- Targeted run: 22,254 passed, 4 skipped; `test_per_set` for the 17 keys
  passed; the sheet's own tests: 38 passed; Ruff clean.
- Full suite: **38,354 passed, 13 skipped in 11m52s**.

### 2026-10-20 — TPhO 14 (2558) national physics olympiad

- Four PDFs: theory and lab papers with a solution each (the solutions
  `ignored`, used to confirm every answer).
- 17 items: 1.1 (charged pendulum in a horizontal field: θ_m = 2 tan⁻¹(qE/mg),
  θ₀, the small-oscillation frequency), 1.2 (railway barrier: the
  counterweight distance for the fastest lift, exact and with τ ≈ MgL/2),
  2.1 (sealed vessel with a water film: P_G, the film thickness, t_B/t_A),
  2.2 (pop gun: the adiabatic gap L, the muzzle speed, the best barrel D),
  3 (eddy heating of a copper disc: peak emf, mean power zπa⁴B₀²ω²/(16ρ)),
  and the saline lab with synthetic data: needle bore from the jet, viscosity
  from Poiseuille, the series viscosity η_c, surface tension from drops.
- Scheme slip: the lab's per-drop volume, 1.20 ml/50 = 0.0240 ml, is used as
  0.0235 ml (γ = 83.6 instead of 85.4 mN/m; both pinned in the test).
- Independent checks include an RK4 swing to the turning point, golden-section
  maximisation of the barrier's angular acceleration, mole counting, an Euler
  adiabatic compression, Simpson-integrated pellet work, ring-by-ring and
  period-averaged eddy power, and bisected radius, viscosity and tension.
  `sheetpipe verify`: 17/17 green, 51 runs.
- A q10 draw could leave negative work (the pellet stops in the barrel); the
  generator now redraws those.
- Targeted run: 22,448 passed, 4 skipped; `test_per_set` for the 17 keys
  passed; the sheet's own tests: 38 passed; Ruff clean.
- Full suite: **38,603 passed, 13 skipped in 11m44s**.

### 2026-10-20 — TPhO 15 (2559) national physics olympiad

- Four PDFs: theory and lab papers with a solution each (the solutions
  `ignored`, used to confirm every answer).
- 23 items: 1.1 (streamlines; the Venturi sprayer's minimum speed
  √(8ρ_wgh/(15ρ_a))), 1.2 (wire stretch with temperature: ΔL₁, ΔL₂, the
  compensating area A = (W/Y₀)(ε/(αY₀) − 1), using the solution's
  consistent second form), 1.3 (vacuum lamp: σA(T⁴ − T₀⁴), I ∝ V^0.6
  generalised to R ∝ T^p), 2 (air conditioner: P′_N₂, V = 77.33 m³, the
  atmosphere's work, 777.6 g condensed, 1929 kJ latent, 2506 kJ total, 77%),
  3 (pump drill: α, b = L(θ₀ − θₙ), ω, the balanced push, mean power,
  k = μr/2), and the LDR lab with synthetic data: γ from log R against
  log x, the lamp's luminous flux, grating wavelengths, the corrected
  response ratio.
- Scheme notes: the lab solution's γ = −0.63 (slope 1.2531) comes from a
  graph whose points differ from its table; the table's 14 readings fit
  slope 1.302 (γ = −0.65), pinned in the test. Its 263 lux uses c₁ rounded
  to 4.3×10⁴ while its 294 lm uses 4.27×10⁴ (rounding, not an error).
- Independent checks include a bisected Venturi suction, stepwise warming
  of the wire, an exact small-ΔT bisection for the area, two hot steady
  states for n, mole counting for the air conditioner, RK4 winding of the
  rope angle, the unwinding torque integrated for ω, and summed blade and
  sphere elements. `sheetpipe verify`: 23/23 green, 69 runs.
- Targeted run: 22,722 passed, 4 skipped; `test_per_set` for the 23 keys
  passed; the sheet's own tests: 51 passed; Ruff clean.
- Full suite: **38,938 passed, 13 skipped in 12m06s**.

### 2026-10-20 — TPhO 16 (2560) national physics olympiad

- Four PDFs: theory (20 pages, the last two background reading) and lab
  papers with a solution each (the solutions `ignored`, used to confirm
  every answer). The text layer was readable, so most of the transcript was
  taken from it and checked against page images.
- 20 items: 1.1 (a planet hitting a resting rock: √(u² + 2gR) − u),
  1.2 (triangle cycle: p_C = 7.5 atm, e = 4.8%, the limit 5%), 1.3 (eye
  resolution: 336 µrad diffraction, 42 µrad cones, 101 µm pixels),
  2 (Mach-Zehnder sugar sensor: 377 ppm per fringe, the bright-port
  intensity, 12 ppm from a 0.6 V reading, the 6 ppm misreading after a
  brightness change), 3 (accelerator: proton speed, the dipole current
  1.14×10⁴ A, beam spreading a₀ and β = 5.94×10⁻⁷ m⁻¹, the quadrupole
  gradient 2μ₀I/(πR²), f = mv/(bqd), the doublet f(f − L)/L), and the
  magnet lab with synthetic data: n from log M against log r, k from the
  fall time against 1/m.
- Scheme slip: the lab's k = 27.05 g·s × 9.78/1.01 m = 0.262 kg/s, printed
  as 0.265 (pinned in the test).
- Independent checks include a finite-mass collision bisection, a
  numerically integrated triangle cycle, the Airy zero from a J₁ series,
  a time-averaged field sum, a finite-length Biot-Savart dipole, shell-summed
  beam forces, four-wire field sums, a thin-lens limit by shrinking the lens,
  and ray-transfer matrices for the doublet. `sheetpipe verify`: 20/20 green,
  60 runs.
- Targeted run: 22,941 passed, 4 skipped; `test_per_set` for the 20 keys
  passed; the sheet's own tests: 44 passed; Ruff clean.
- Full suite: **39,228 passed, 13 skipped in 28m19s** (slower than usual
  on this run).

### 2026-10-20 — TPhO 17 (2561) national physics olympiad

- Three PDFs: theory paper, its solution (a scan whose text layer is
  unreadable; `ignored`, used to confirm the answers it shows legibly) and
  the lab paper (no lab solution). The theory paper's text layer has a
  garbled maths font, so equations were read from page images.
- 22 items: 1.1 (a mass bouncing on a spinning beam: L = 2v² sin θ₀/g,
  MLω = 6mv, m/M = θ₀ tan θ₀/3 for the smallest turn 2θ₀), 1.2 (vacuum
  flask: net flow ε₁ε₂σ(T₁⁴ − T₂⁴)/(ε₁ + ε₂ − ε₁ε₂), 6.24 days to melt),
  1.3 (falling rod on a smooth floor: a_B and a_C, strings slack above
  54.7°; 1.3 d is left unanswered), 2 (watt balance: B_r = 0.081 T,
  m = 1.0 kg, m = VI/(ug), the Josephson voltage, the Hall resistance
  h/(νe²), the relative error 1.8×10⁻⁸), 3 (acoustic levitation: P_m, c,
  kinetic and momentum densities, the second-order mean pressure, the push
  of 2.9×10⁻³ N/m² at 120 dB), and the rice lab with synthetic data: the
  heap angle, α₁ from the rolling cylinder, the packing density.
- Scheme note: the lab's linearisation sin θ_c = 0.508 η sin α₁ + const
  does not match its own x_cm(η) (tangent 16/(3π²) = 0.540; a fit over its
  range gives 0.522). The generated item follows the paper's equation (2);
  a test pins the exact tangent.
- Independent checks include a stepped projectile, an elastic-impact
  bisection for the spin, an explicit bounce-by-bounce radiation sum, a
  3 × 3 force-torque system for the rod, a segment-summed coil force,
  dimensional exponents by substitution, worst-case error propagation,
  period averages of the sound fields, and the intensity route for the push.
  `sheetpipe verify`: 22/22 green, 66 runs.
- Targeted run: 23,193 passed, 4 skipped; `test_per_set` for the 22 keys
  passed; the sheet's own tests: 48 passed; Ruff clean.
- Full suite: **39,546 passed, 13 skipped in 14m12s**.

### 2026-10-21 — TPhO 18 (2562) national physics olympiad

- Two PDFs, the theory paper and the LED lab paper, both with clean text
  layers; the folder has no solutions, so every answer is derived here and
  checked by an independent route.
- 24 items: 1 (hydraulic jump: momentum flux ρLh₁v₁², the net hydrostatic
  force, h₂ = (h₁/2)[√(1 + 8v₁²/(gh₁)) − 1], the energy loss with k = 1/4,
  the circular jump R = 4Q²/(π²d²gH²)), 2 (power transmission: P_LR_w/V_L²
  = 0.207, solenoid L = μ₀n²πr²ℓ, M = √(L₁L₂), the primary current, the line
  loss 2.07×10⁻⁷ with a 1000:1 transformer), 3 (protostars: the Sun's
  surface 5.80×10³ K, the binary K.E. = Gm²/(4r), A = 3/5, the virial
  temperature 4.61×10⁶ K, dE/dT = −2.48×10³⁴ J/K, α = 1/2, N/V =
  4.36×10³² m⁻³, M_min = 2.0×10²⁹ kg ≈ 0.1 M☉), and the LED lab with
  synthetic data: the ideality factor, I₀, R_s, the infrared wavelength from
  V_t against 1/λ, the fill factor, R_SH. 2.6 and 3.8 (qualitative) have no
  generator; lab 3.2 C is left unanswered.
- Readings: 1.5's form k ρg(h₂ − h₁)(h₂² + h₁²)/(h₁h₂) needs the energy
  per volume ½ρv² + ½ρgh (k = 1/4); the head h + v²/2g gives the textbook
  (h₂ − h₁)³/(4h₁h₂) instead (a test pins both). 3.10's "smallest N/V" is
  read as the density where the lightest igniting cloud peaks, P_deg =
  P_ideal, which also minimises the mass in 3.11 (a test checks both agree).
- Independent checks include a strip-summed hydrostatic thrust, a momentum
  bisection for h₂, complex phasors for the transformer, an ideal-transformer
  line current, a shell-summed self-energy, an integrated hydrostatic centre
  pressure, golden-section searches for the ignition density and mass,
  centred least squares for the lab lines, and bisections for R_s and R_SH.
  `sheetpipe verify`: 24/24 green, 72 runs.
- Generators reject a draw whose choices mix plain and scientific numbers;
  stems state small readings as mantissa×10ⁿ in plain text.
- Bank index: only the folder's two files were added (a scan also listed
  unrelated new files elsewhere in the bank, left unindexed).
- Targeted run: 23,469 passed, 4 skipped; `test_per_set` for the 24 keys
  passed; the sheet's own tests: 54 passed; Ruff clean.
- Full suite: **39,894 passed, 13 skipped in 14m06s**.

### 2026-10-21 — TPhO 19 (2563) national physics olympiad

- Eight PDFs: three theory problems and the lab, each with its own solution
  (the four solutions `ignored`, used to confirm every answer). Clean text
  layers; the lab's part 3 formula was checked on the page image
  (T = 2μNW₁√(π/(4k))√d exp(k/d) + T₀).
- 20 items: 1.1 (strobe-lit drops: u′ = √(2gh)Δt/(T₀ + Δt),
  a′ = g(Δt/(T₀ + Δt))², A = d₀τ/(T₀²ω)), 1.2 (optical tweezer: δ, photon
  count, F_x, ω² = 4P(n − 1)/(mcRn)), 2 (lapse rates: T₁ = 5.95 °C,
  α = 9.78 K/km, z₁ = 1.44 km and z₂ = 2.90 km, T₂ = −1.7 °C, −5.2 °C/km),
  3 (lensing by Fermat's principle: y², β, the Einstein ring mass
  3.55×10⁴¹ kg), and the interleaved-notebook lab with synthetic data
  (μ from single pulls, the T–N slope and intercept, k and μ from the
  self-amplified pulls). 1.1 a), 1.2 c), 3.1 and the derivations share items.
- Readings: 2.8 reads β(T₂) off the paper's graph; the generated item uses a
  straight line through the solution's β(T₁) = 6.0×10⁻³ with the slope its
  answer implies (0.349×10⁻³ per °C), which reproduces −1.7 °C. The lab's
  part 2 slope in the solution is hand-drawn (0.863 N/sheet, μ = 0.57);
  least squares over the same N ≤ 8 points gives 0.935 (μ = 0.62) and
  T₀ = −0.385 N. The solution converts with 273 K (T₁ = 5.95 °C; 5.94 °C
  with 273.15).
- Independent checks include a two-flash fit for the strobe, the
  quarter-cycle flash sum, exact ray tracing through the sphere, a numerical
  restoring stiffness, integrated adiabatic climbs, a moist-ascent bisection
  and stepping, a golden-section Fermat minimum over the exact path, and
  centred least squares. `sheetpipe verify`: 20/20 green, 60 runs.
- Targeted run: 23,686 passed, 4 skipped; `test_per_set` for the 20 keys
  passed; the sheet's own tests: 45 passed; Ruff clean.
- Full suite: **40,185 passed, 13 skipped in 14m21s**.

### 2026-10-21 — TPhO 20 (2564) national physics olympiad

- Two PDFs, each with its solution bound in (theory 35 pages, lab 21);
  clean text layers.
- 29 items: 1 (rolling thin tube: a = ½g sin θ cos φ, μ ≥ ½tan θ√(1 +
  3sin²φ); loose half cylinder: a = ((m′ + m)/(2m′ + m))g sin θ and the
  tilt β; welded: θ_min = sin⁻¹(k′ sin θ₀) with θ₀ = tan(θ₀/2) = 2.33 rad,
  the kinetic energy, ω at the top and the normal force), 2 (vacuum diode:
  single-electron speed, the Child–Langmuir current, V ∝ x^{4/3}, the space
  charge and the anode charge), 3.1 (breathing: p_D, the work 2.7 J, 30.9
  kcal/day, ΔU = 22.1 J, Q = 24.8 J, the heat-to-work ratio), 3.2 (bilens:
  |v|, the image separation, L_max, fringe spacing λf/a, the most fringes),
  and the cantilever lab with synthetic data (E from the bare sag and from
  the Δy–m slope, the slope change e_N, E and the equivalent mass from
  vibration).
- Scheme notes: 2 g)'s first method gives σ₊ = −(4/3)ε₀V_d/d; its second
  method and neutrality give +, which the item uses (a test pins it). In
  3.1 the α values are graph readings; h)'s w_O = −1.94 J needs α_O ≈ 3.335
  L, and the tabulated 3.35 L gives −1.91 J and a ratio of 31 against 32.6
  (a test pins the sensitivity). The lab's part 1 slope is a drawn line
  (62 GPa; least squares 60.5); its part 3 line is the least-squares fit.
- Independent checks include a Cramer force–torque solve, energy for the
  loose half cylinder, a golden-section worst turn, inertia about the
  contact point, a finite-difference normal force, a stepped electron, a
  Poisson first-integral quadrature for the diode, sliced lung work, ray
  tracing and beam-overlap searches for the bilens, and centred least
  squares. `sheetpipe verify`: 29/29 green, 87 runs.
- Targeted run: 24,029 passed, 4 skipped; `test_per_set` for the 29 keys
  passed; the sheet's own tests: 63 passed; Ruff clean.
- Full suite: **40,602 passed, 13 skipped in 12m59s**.

### 2026-10-21 — TPhO 21 (2565) national physics olympiad

- Two PDFs, each with its solution bound in (theory 24 pages, lab 25);
  clean text layers apart from a few lost fraction slashes.
- 22 items: 1 (a charge in a dipole's field: the axial field, |E| at
  (r, θ), the circling charge's L_z with θ_c = 125.3°, the top speed and the
  swing period), 2 (magnetic cooling: M/(Nμ) = tanh x, S/(Nk_B), χ = Nμ²/k_BT,
  the neighbours' field B_L, T_f = (B_L/B_H)T_i, the heat Q/N), 3 (sonic
  flow: incompressible P₁, T₁ and P₁ from the Mach number, Q(β), the
  critical pressure and the choked flow), and the permanent-magnet lab with
  synthetic data (n and M from log B against log x, B₀ of an iron loop with
  an air gap, M from half-magnet flux, flux summed over rings).
- Scheme notes: 1 g)'s period is written 10.3/β, but its own approximation
  gives 10.44/β (exact 10.49/β); the item uses the paper's approximation and
  a test pins both. 2 i) and k) round 1.85 mT to 2 mT and 2.5×10⁻²⁴ J to
  3×10⁻²⁴ J. The lab's part 1 line is drawn (n = −2.86, M = 1.2×10⁶ A/m);
  least squares gives −2.90 and 1.08×10⁶ A/m. Its part 2 slope is the
  least-squares one.
- Generators: q09's r² slip now stays in the plain-number range (in nm), as
  the format guard otherwise redrew forever; the spin items use cold states
  so that tanh x and its linearisation stay apart.
- Independent checks include two-charge Coulomb sums, a bisected orbit
  angle, a velocity-Verlet swing, the exact period integral, Boltzmann
  weights, multinomial entropy via lgamma, an entropy-matching bisection,
  integrated B dM heat, an enthalpy bisection, a golden-section flow peak,
  the sonic state, and centred least squares. `sheetpipe verify`: 22/22
  green, 66 runs.
- Targeted run: 24,263 passed, 4 skipped; `test_per_set` for the 22 keys
  passed; the sheet's own tests: 49 passed; Ruff clean.
- Full suite: **40,921 passed, 13 skipped in 14m22s**.

### 2026-10-21 — POSN chemistry 2560, MC34–36

- Reviewed the p10 phase-change choices, NaCl lattice drawing, and Charles-law numbers; added independent solvers, three variants, generators and knowledge units for each.
- MC34's broad ionic/covalent vapor-pressure claim is expressed as a specific NaCl/iodine comparison in the adaptation. MC35's 14/13 visible-ion crop is identified as a finite drawing, not a formula unit. MC36 uses kelvin and reports 96.6 cm³.
- The paper remains partial at 36/70; the full suite is deferred until all 70 questions are digested, per the requested test cadence.
- Wave validation: 36/36 sheet solvers and 111 variants green, 807 knowledge units in 673 files with zero validation problems, source coverage 36/70. The focused sheet/set checks passed (248), followed by 37 rechecks after tightening independent verification. Registry, provenance, golden, layout and safety checks passed (16,355); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC37–39

- Reviewed p11 gas questions and added solvers, independent checks, three variants, generators, and knowledge units for each. MC37 chooses helium's highest-temperature/lowest-pressure condition; MC38 defines STP and uses absolute temperature; MC39 tests proportionality using kelvin.
- MC39 initially exposed a normalization mistake in the independent ideal-gas check and a choice-length cue. Both were corrected before acceptance; the choices now use equal-length statement labels.
- The paper remains partial at 39/70. The full suite stays deferred until all 70 questions are digested.
- Wave validation: 39/39 sheet solvers and 120 variants green; 810 knowledge units in 676 files with zero problems; source coverage 39/70. Focused sheet/set checks passed (267). Registry checks passed 16,366 cases and exposed one q37 safety-style issue; after replacing the method reference, the affected 41 checks and sheet verification passed. Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC40–42

- Reviewed p11 gas-density, Graham-law, and Zn–Cu alloy questions. Added independently checked solvers, three variants, generators, and knowledge units for each.
- MC40 uses the printed STP convention 22.4 L/mol. MC41's equal-amount effusion times scale as sqrt(M). MC42 uses Zn=65.0 and Cl=35.5, giving 1.30 g Zn and 74.0% Cu.
- Wave validation: 42/42 sheet solvers and 129 variant checks green; 813 knowledge units in 679 files with zero problems; source coverage 42/70; focused sheet/set checks passed (286). The full suite remains deferred until the entire sheet is digested.
- Targeted registry, provenance, safety, golden and layout checks passed (16,379); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC43–45

- Reviewed the p11–p12 reactions, units and choices; added independently checked solvers, three variants, generators and knowledge units for each item.
- MC43 has two true printed answers: 0.36 kg C and 672 dm³ CO₂. Its adaptation asks for the pair of correct statements. MC44 gives 205 L CO₂ from 240 g LiOH at 500 K and 1 atm. MC45 identifies BaCO₃ from matching acid, gas and sample-mass data.
- The paper remains partial at 45/70; the full suite remains deferred until all 70 questions are digested.
- Wave validation: 45/45 sheet solvers and 138 variants green; 816 knowledge units in 682 files with zero validation problems; source coverage 45/70. Focused sheet/set checks passed (305), new-key provenance/safety/golden checks passed (12), curriculum/stage/layout/manifest checks passed (46), and Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC46–48

- Reviewed p12 methanol, hydrate and sample-mass questions; added independently checked solvers, three variants, generators and knowledge units for each.
- MC46's CO is limiting and gives 400 g methanol. MC47 counts two H atoms per water molecule to get 1.57×10²⁴ H atoms. MC48 converts all three samples to grams, giving a > b > c.
- Wave validation so far: 48/48 sheet solvers and 147 variants green; 819 knowledge units in 685 files with zero problems; source coverage 48/70; focused sheet/set checks passed (324). The full suite remains deferred until the entire sheet is digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC49–51

- Reviewed p12–p13 hydrocarbon combustion, BaSO₄ precipitation, and Zn/HCl questions; added independent solvers, three variants, generators and knowledge units for each.
- MC49 gives C₄H₁₀ and 100 cm³ water vapor. MC50's printed “all sulfate precipitates” permits excess BaCl₂, so X=40 cm³ needs the exact-addition condition stated in the adaptation; BaSO₄ is 2.33 g and Na⁺ is 0.92% w/v under that condition. MC51 balances Zn+2HCl, giving 0.040 mol HCl consumed and 0.560 mol left, so printed claim c is false.
- Wave validation so far: 51/51 sheet solvers and 156 variants green; 822 knowledge units in 688 files with zero problems; source coverage 51/70; focused sheet/set checks passed (343). Full suite remains deferred until all 70 questions are digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC52–54

- Reviewed p13 product-yield, ammonia-decomposition, and hydrate-dilution questions; added independent solvers, three variants, generators and knowledge units for each.
- MC52 finds C's molar mass as 44 g/mol from the limiting reactant. MC53 gives a hydrogen mole fraction of 0.72. MC54 gives a 62.5 cm³ aliquot of MgCl₂ stock prepared from its hexahydrate.
- Wave validation: 54/54 sheet solvers and 165 variant runs green; 825 knowledge units in 691 files with zero problems; source coverage 54/70; focused sheet/set checks passed (362). The full suite remains deferred until the entire sheet is digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC55–57

- Reviewed p13–p14 solution-concentration questions, including MC57's printed mass table; added independent solvers, three variants, generators and knowledge units for each.
- MC55 converts 3.50 M H₂SO₄ at 1.20 g/cm³ to 4.08 mol/kg of water. MC56 gives 0.500 M NaClO after fourfold dilution. MC57 needs 0.505 g KNO₃ and 0.828 g Pb(NO₃)₂ for the specified mixed solution.
- Wave validation: 57/57 sheet solvers and 174 variant runs green; 828 knowledge units in 694 files with zero problems; source coverage 57/70; focused sheet/set checks passed (381). The full suite remains deferred until the entire sheet is digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, MC58–60

- Reviewed p14–p15 chloride-dilution, mixed CaCl₂ and colligative-property questions; added independently checked solvers, three variants, generators and knowledge units for each. This completes all 60 multiple-choice items; the ten written questions remain.
- MC58 needs 6 cm³ CdCl₂ stock plus 12 cm³ added water. MC59's final CaCl₂ mass concentration is 35.5 g/L. MC60's true printed statement is that A's boiling-point elevation exceeds C's by 0.199 °C; the adaptation asks for that value directly.
- Wave validation: 60/60 sheet solvers and 183 variant runs green; 831 knowledge units in 697 files with zero problems; source coverage 60/70; focused sheet/set checks passed (400). The full suite remains deferred until the ten written questions are digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, written 1–3 (internal 61–63)

- Reviewed p16's three written prompts and answer blanks; added paired-answer solvers, independent checks, three variants, generators and knowledge units for each.
- Written 1 gives neutral Ni as [Ar]3d8 4s2 and Cu⁺ as [Ar]3d10. Written 2 selects NaIO₄ with I at +7 and OF₂ with F at −1. Written 3 leaves 12.5 g I-131 after 16.2 days (two half-lives).
- Wave validation: 63/63 sheet solvers and 192 variant runs green; 834 knowledge units in 700 files with zero problems; source coverage 63/70; focused sheet/set checks passed (419). The full suite remains deferred until the seven remaining written questions are digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, written 4–6 (internal 64–66)

- Reviewed p17–p18 periodic-trend, Born–Haber and bond-energy questions; added independently checked solvers, three variants, generators and knowledge units for each.
- Written 4 gives G<E<D<A and basic oxides A₂E/DE (Na₂O/MgO). Its adaptation asks explicitly for basic oxides. Written 5 gives lattice *formation* enthalpy −2535 kJ/mol; its final source blank says MgF₂ despite abstract M/G in the data, so the adaptation uses MG₂. Written 6 finds both reactions exothermic with a 190 kJ per-mole-product enthalpy difference.
- Wave validation: 66/66 sheet solvers and 201 variant runs green; 837 knowledge units in 703 files with zero problems; source coverage 66/70; focused sheet/set checks passed (438). The full suite remains deferred until the four remaining written questions are digested.
- New-key provenance/safety/golden checks passed (12); curriculum/stage/layout/manifest checks passed (46); Ruff and whitespace checks passed.

### 2026-10-21 — POSN chemistry 2560, written 7–10 (internal 67–70)

- Reviewed p18–p19's final four written questions; added independently checked solvers, three variants, generators and knowledge units for each. This completes all 70 items.
- Written 7 gives 12.0 g D and 4.5 g E; written 8 gives C₃H₆O; written 9 needs 568 g Cl₂ and produces 1043 g KCl; written 10 gives 118 g/mol and 1.50 mol/kg. Written 9 says “four reactions” but prints three, and the adaptation states the three printed equations.
- Completion validation: 70/70 sheet solvers and 213 variant runs green; 841 knowledge units in 707 files with zero problems; source coverage 70/70. Focused sheet/set checks passed (201), bank checks passed (353), registry checks passed (588), and Ruff and whitespace checks passed. The bank entry is green.
- Completed-sheet full suite: 39,883 passed, 13 skipped, two PDF explorer tests errored at setup because the workspace sandbox denied a local HTTP-server socket bind. Those exact two tests passed when rerun with loopback access; no test assertion failed.

### 2026-10-21 — POSN chemistry 2561, MC1–3

- Created the next isolated worktree from the completed 2560 branch, fetched the 2561 paper, and extracted all 75 declared items. Visually reviewed p3 and implemented independently checked solvers, three variants, generators, and knowledge claims for the first three questions.
- The private digest records only short descriptions of these reviewed questions. The source MC3's stated count of five lines conflicts with its four labels; its adaptation explicitly says four.
- Wave validation: 3/3 sheet solvers and nine variants green; 843 knowledge units in 709 files with zero validation problems; the reviewed three source records are claimed. Focused generator/golden checks passed (46), sheet-pipeline checks passed (18), and registry/provenance/safety/layout checks passed (515). Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC4–6

- Reviewed the remaining p3 questions and added independent solvers, three variants, generators, and knowledge units. MC4's guaranteed second-shell count is clarified as an “always” statement; MC5 identifies fluorine. MC6's IE₂ order was checked against [NIST ASD](https://physics.nist.gov/cgi-bin/ASD/ie.pl?at_num_out=on&biblio=on&e_out=0&el_name_out=on&format=0&ion_charge_out=on&ion_conf_out=on&level_out=on&order=0&seq_out=on&shells_out=on&sp_name_out=on&spectra=H-Og+II&submit=Retrieve+Data&unc_out=on&units=1); K < Ca is false, while Se < Br is true.
- Wave validation: 6/6 sheet solvers and 18 variants green; 846 knowledge units in 712 files with zero validation problems; all six reviewed source records are claimed. Focused sheet/set checks passed (31), sheet-pipeline checks passed (33), and registry checks passed 526 cases. One q05 safety-style issue was corrected, then its affected safety check, solver-pool test, sheet verification, Ruff, and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC7–9

- Reviewed p4 and MC9's oxide-pair table. Added independent solvers, three variants, generators and knowledge claims for all three questions. MC7 gives the radius values explicitly because mixed atomic/ionic conventions vary. MC8 supplies empirical data and specifies grey As melting under pressure. MC9 pairs SO₃ and Na₂O.
- Wave validation: 9/9 sheet solvers and 27 variants green; 849 knowledge units in 715 files with zero validation problems; all nine reviewed source records are claimed. Focused sheet/set checks passed (37), sheet-pipeline checks passed (48), registry/provenance/safety/layout checks passed (539), and Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC10–12

- Reviewed p4 and added independent solvers, three variants, generators, and knowledge claims for all three questions. MC10 identifies MgI₂; MC11 identifies phosphorus; MC12 selects K₂Cr₂O₇ with FeCl₃. The source's Cl₂O distractor has concentration-dependent aqueous color, so the adaptation uses NaCl for a unique answer.
- Wave validation: 12/12 sheet solvers and 36 variants green; 852 knowledge units in 718 files with zero validation problems; all twelve reviewed source records are claimed. Focused sheet/set checks passed (36), sheet-pipeline checks passed (63), registry/provenance/safety/layout checks passed (551), and Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC13–15

- Reviewed p5 and MC13's two tables. Added independently checked solvers, three variants, generators, and knowledge claims. MC13 is restated as precipitation observations; MC14 separates coordination complexes from simple salts and oxides; MC15 explicitly labels β⁻ versus β⁺.
- Wave validation: 15/15 sheet solvers and 45 variants green; 855 knowledge units in 721 files with zero validation problems; all fifteen reviewed source records are claimed. Focused sheet/set checks passed (42), sheet-pipeline checks passed (78), registry/provenance/safety/layout checks passed (563), and Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC16–18

- Reviewed p5's four decay/growth graphs and p6's nuclear equations and oxide question. The adaptation expresses the four graphs as numerical values, without source artwork. Added independent solvers, three variants, generators and knowledge claims for all three questions.
- Wave validation: 18/18 sheet solvers and 54 variants green; 858 knowledge units in 724 files with zero validation problems; all eighteen reviewed source records are claimed. Focused sheet/set checks passed (48), sheet-pipeline checks passed (93), registry/provenance/safety/layout checks passed (575), and Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC19–21

- Reviewed p6 and MC21's bond-count table. Added independent solvers, three variants, generators and knowledge claims. MC20's printed intended equation is unbalanced; the adaptation repairs the missing coefficients on M and H₂O so exactly one equation is correct.
- Wave validation: 21/21 sheet solvers and 63 variants green; 861 knowledge units in 727 files with zero validation problems; all twenty-one reviewed source records are claimed. Focused sheet/set checks passed (74), sheet-pipeline checks passed (108), registry/provenance/safety/layout checks passed (587), and Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC37–39

- Reviewed p9 precipitation, alloy and acidic permanganate questions. Added independent solvers, three numerical variants, generators, named misconceptions and knowledge claims for each. MC37 states additive volumes; MC38 defines 0°C/1 atm as 22.4 L/mol; MC39 counts initial ferric ions and the five-to-one redox ratio.
- Wave validation: 39/39 sheet solvers and 117 variant runs green; 879 knowledge units in 745 files with zero validation problems; source coverage 39/39. Focused sheet/set checks passed (43), registry/provenance/safety/layout checks passed (659), and the partial-digest bank contract now passes. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC40–42

- Reviewed p10 diborane yield, the two-stage azide/nitrate nitrogen production, and trona acid equivalents. Added independent solvers, three numerical variants, generators, named misconceptions and knowledge claims for each. MC41’s adaptation asks for one decimal because the printed R gives 49.54 g while the closest source choice is 49 g.
- Wave validation: 42/42 sheet solvers and 126 variant runs green; 882 knowledge units in 748 files with zero validation problems; source coverage 42/42. Focused sheet/set checks passed (46), registry/provenance/safety/layout checks passed (671), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC43–45

- Reviewed p10 superoxide oxygen production, acid identification from density and concentration, and sodium-ion concentration after mixing sulfate and phosphate. Added independent solvers, three numerical variants, generators, named misconceptions and knowledge claims for each. MC43 includes a CO₂-limited variant; MC44's variants identify all four candidate acids.
- Wave validation: 45/45 sheet solvers and 135 variant runs green; 885 knowledge units in 751 files with zero validation problems; source coverage 45/45. Focused sheet/set checks passed (49). Registry/provenance/safety/layout checks passed (683 total, with one q44 safety-style correction and affected recheck); the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC46–48

- Reviewed p11 chlorine generation from concentrated hydrochloric acid, acetic acid left after bicarbonate reaction, and a target hydroxide concentration made from ppm Ba(OH)₂ plus concentrated NaOH. Added independent solvers, three numerical variants, generators, named misconceptions and knowledge claims for each. MC46 explicitly asks for the mass of HCl solution.
- Wave validation: 48/48 sheet solvers and 144 variant runs green; 888 knowledge units in 754 files with zero validation problems; source coverage 48/48. Focused sheet/set checks passed (52), registry/provenance/safety/layout checks passed (695), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC49–51

- Reviewed p11–12 colligative-property questions. Added independent solvers, three numerical variants, generators, named misconceptions and knowledge claims for each. MC49 and MC51 explicitly assume nonvolatile, nondissociating solutes; MC50 transfers equal molality between two solvents.
- Wave validation: 51/51 sheet solvers and 153 variant runs green; 891 knowledge units in 757 files with zero validation problems; source coverage 51/51. Focused sheet/set checks passed (55), registry/provenance/safety/layout checks passed (707), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC52–54

- Reviewed p12 solid-bonding and vapor-pressure questions. Added independent solvers, three variants, generators, named misconceptions and knowledge claims. MC54 adapts the source graph as numerical vapor pressures, preserving A > B > C.
- Wave validation: 54/54 sheet solvers and 162 variant runs green; 894 knowledge units in 760 files with zero validation problems; source coverage 54/54. Focused generator tests passed (55), catalog checks passed (3), registry/provenance/safety/layout checks passed (719), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC55–57

- Reviewed p13 temperature/phase table, lotus-leaf wetting, and kinetic-gas statements. Added independent solvers, three variants, generators, named misconceptions and knowledge claims. MC56 specifies untreated clean glass for an unambiguous surface comparison.
- Wave validation: 57/57 sheet solvers and 171 variant runs green; 897 knowledge units in 763 files with zero validation problems; source coverage 57/57. Focused generator tests passed (58), catalog checks passed (3), registry/provenance/safety/layout checks passed (731), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, MC58–60

- Reviewed p13–14 gas density/diffusion, Boyle-law volume ratio and rising-bubble combined gas law. Added independent solvers, three variants, generators, named misconceptions and knowledge claims. MC59 has two equivalent printed options; the adaptation normalizes all choices to x:1 and removes the duplicate. Part I is now complete; fifteen written items remain.
- Wave validation: 60/60 sheet solvers and 180 variant runs green; 900 knowledge units in 766 files with zero validation problems; source coverage 60/60. Focused generator tests passed (61), catalog checks passed (3), registry/provenance/safety/layout checks passed (743), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, written 1–3 (items 61–63)

- Reviewed Zr ground-state configuration, periodic size/ionic formula from outer configurations, and the CH₂BrCl isotope fraction. Added independently checked solvers, three variants, generators, named misconceptions and knowledge claims. The Zr generator explicitly requests noble-gas shorthand; the symbolic question fixes n=3.
- Wave validation: 63/63 sheet solvers and 189 variant runs green; 903 knowledge units in 769 files with zero validation problems; source coverage 63/63. Focused generator tests passed (64), catalog checks passed (3), registry/provenance/safety/layout checks passed (755), and the partial-digest bank check passed. Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, written 4–9 (items 64–69)

- Reviewed six written questions covering Cr/Mn/Fe, Es synthesis and decay, a Born–Haber cycle, COF₂ Lewis structure, aluminium per pancake and phosphate back titration. Added independently checked solvers, three variants, generators, named misconceptions and knowledge claims. The COF₂ adaptation names dipole–dipole attraction as the strongest specific interaction while acknowledging dispersion.
- Wave validation: 69/69 sheet solvers and 207 variant runs green; 909 knowledge units in 775 files with zero validation problems; source coverage 69/69. Focused generator tests passed (70), new-set choice checks passed (6), registry/provenance/safety/layout checks passed (779), and the partial-digest bank check passed (2). Ruff and whitespace checks passed. The full suite remains deferred until 75/75.

### 2026-10-21 — POSN chemistry 2561, written 10–15 (items 70–75)

- Reviewed the final six written questions: C/H/Br empirical and molecular formulas, solvent evaporation from boiling elevation, mole fraction and molarity after dilution, vapor-pressure order, a heated oxygen cylinder, and Graham-law effusion. Added independent solvers, three variants, generators, named misconceptions and knowledge claims. The vapor-pressure adaptation specifies a common temperature where all four substances can be liquids; its order agrees with [NIST methane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C74828&Type=TBOIL), [ethanol](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Type=TBOIL), [ethyl ether](https://webbook.nist.gov/cgi/cbook.cgi?ID=C60297&Type=TBOIL) and [silane](https://webbook.nist.gov/cgi/cbook.cgi?ID=C7803625&Mask=1E9F) phase data.
- Final validation: 75/75 solvers and 225 variant runs green, 915 knowledge units in 781 topic files with zero validation problems, and source coverage 75/75. Focused generator tests passed (76), new-set choice checks passed (6), registry/provenance/safety/layout checks passed after the q73 style correction (803 including the corrected case), and golden/layout checks passed (4613). The completed-sheet full suite passed: 40,866 passed, 13 skipped. Two older sheet-answer strings were adjusted to match solver precision; the PDF explorer tests were rerun with loopback socket access after the default sandbox denied binding. Ruff and whitespace checks passed. The bank entry is `green`.

### 2026-10-21 — POSN chemistry 2562, MC1–12

- Began a separate worktree from the completed 2561 branch. The public 2562 PDF matched the bank LFS pointer exactly (SHA-256 `bfbfed6dd6f66f523a4baf10c3c9359f5273e64d2337423b0dbafd17bf647a18`). Extracted 75/75 questions from 17 pages; reviewed the first twelve, including q12's table crop.
- Added twelve independent solvers, three variants each, twelve generators, named mistakes, knowledge claims and a private partial digest. Source q3's energy-level assumption is explicit in the generated version. Public metadata contains only reviewed paraphrases; unreviewed extracted text and stubs were removed.
- Targeted validation: 12/12 solver contracts green, 12/12 knowledge claims, 924 knowledge units with zero validation problems, per-set and sheetpipe checks passed, catalog/stage/safety/provenance/golden/layout checks passed after correcting one choice-length cue and the new curriculum filing. Ruff passed. Full suite deferred to sheet completion.

### 2026-11-15 — Entire bank organization and duplicate audit

- Organized source collections under `สนามสอบ/<venue>/` or `ระดับ/<level>/`,
  retaining source filenames and relative collection structure. Compatibility
  directory symlinks preserve old source and pipeline artifact paths.
- Updated bank index, sheet package source paths, knowledge claims, provenance,
  transcripts, digests, documentation and applicable tests. Existing 8,168 index
  records retained their stages, sheet IDs, item counts and stale flags.
- Audited all 8,734 source PDFs: 7,793 local files hashed with full SHA-256,
  plus 941 LFS placeholders compared using their content OIDs. Found 91 duplicate
  groups with 92 additional copies; retained all copies and marked duplicate_of.
- Added 609 missing index entries for LFS PDFs; probing awaits content download.
  Three generated output PDFs remain indexed as outputs.
- Validation: 39 targeted bank/transcript/answer-key tests passed, 2 skipped;
  all indexed PDF paths exist, sheet-package source references resolve,
  and all 7,668 Roonpii manifest paths match index entries.
- Detailed duplicate audit: private bank `_notes/BANK_DUPLICATES.json`.


### 2026-11-15 — Subject-first bank layout

- Applied the requested `[subject]/[exam venue or level]/` hierarchy to all
  8,734 source PDFs. Kept source collection subfolders and filenames where useful.
- Updated index paths, package sources, knowledge claims, provenance and mirrored
  transcript/digest/extraction locations, retaining compatibility aliases.
- Preserved every existing stage, sheet ID, item count and stale flag. Verified
  all indexed PDFs, answer-key and duplicate links, package references, and all
  7,668 Roonpii manifest paths. Scanner excludes file aliases.
- Targeted bank, transcript and answer-key tests: 40 passed, 2 skipped.
- Private migration map: `_notes/SUBJECT_ORGANIZATION.json`.


### 2026-11-15 — English folder names

Renamed subject, venue, level and collection folders to English and updated index and references. Preserved all 8,777 records and their digestion progress. All indexed source PDF folder names are free of Thai characters. Targeted tests: 40 passed, 2 skipped; Ruff and diff checks passed.


### 2026-11-15 — Consolidate duplicate sheets

- Verified full content hashes (or LFS OIDs) for 92 duplicate entries and consolidated them into canonical copies, preserving compatibility links and updating active path references. Kept removed records in the private deduplication audit.
- Retained all stages and question counts; 8,642 unique source PDFs remain: 8,308 new, 305 generated, 27 green, 2 ignored.
- Preserved local availability by populating 40 canonical LFS placeholders from the matching original download URLs, verifying full SHA-256 checksums. All 7,668 imported download records still resolve to local PDFs.
- Validation: no duplicate content hashes remain among source-PDF index entries; all aliases, indexed files and package references resolve. Targeted bank/transcript/answer-key tests: 40 passed, 2 skipped.


### 2026-11-15 — Migration review before publication

- Reviewed source-code changes: generator computations are unchanged; updated
  source paths and added alias-aware bank selection/fetching. Regression tests
  cover skipping aliases during scans and fetching canonical LFS content from
  legacy filenames and folder globs.
- Verified a clean bank checkout: every indexed path and import catalog path
  resolves; no broken aliases; all 8,645 regular PDF files are valid LFS pointers.
- Knowledge validation: 545 units in 411 topic files, zero problems.
- Full regression run: 36,794 passed, 9 skipped; one stale probability-folder
  prefix failed and two localhost tests were blocked by the sandbox. Corrected
  the prefix and remaining terminal directory references. Focused reruns:
  9,931 passed (bank, knowledge, provenance, golden draws); both server tests
  passed with localhost permission. Ruff and main-repository diff checks pass.
- Private bank commit: `2ec4942`, branch `chore/organize-sheet-bank`.


### 2026-11-15 — Remove legacy bank aliases

- Removed all 9,429 compatibility symlinks and empty intermediate folders.
  The bank root now exposes canonical subject folders plus supporting folders.
- Moved the import catalog to `_notes/roonpii/MANIFEST.json` and re-keyed its
  ignored metadata entry. Updated sheet notes, active manifests, skill examples,
  an administration helper and remaining abbreviated directory citations.
- Verified every indexed file, all 7,668 successful import records, all 27 sheet
  package sources, all digest sources and manifest-relative PDF filenames.
  Preserved every stage, sheet ID, item count and stale flag. All 19 distinct
  declared bank citations resolve. No duplicate PDFs or symlinks remain.
- Added an integration regression for canonical layout and metadata placement.
  Validation: 9,953 tests passed, 2 skipped; Ruff and main diff checks passed.
- Historical alias mappings remain in the private `_notes/ALIAS_REMOVAL.json`.
  Old source aliases are intentionally no longer supported; use canonical paths.

### 2026-11-16 — Primary 2 mathematics, text-layer-first batch

- Prioritized the thinnest school maths grade: ป.2 had 110 generators (ป.1 had 111). Selected two usable text PDFs: `mathematics/level/primary-2/4157-2-2564-1-3.pdf` and `mathematics/level/primary-2/4178-2-2567-2-3.pdf`.
- Extracted from their text layers, reviewed every exercise page and the answer tables visually, and used the existing transcript interchange route to convert 21 + 20 questions. No OCR, source PDF changes, or general splitter changes. Private extraction, independent SymPy checks for every answer, and review notes are under `_notes/primary-2-text-first/`.
- Idempotent public mapping: `docs/for_admin/sheet_digestion_primary2.py`. Eighteen Primary 2 knowledge units claim all 41 questions; existing generators are reused for covered skills. Nine contextual gaps add generators in existing addition/subtraction, multiplication, division, money and time unit files, all in application stage 3 with adapted provenance.
- New keys: `comparison_amount_p2`, `half_dozen_packs_p2`, `daily_total_weeks_p2`, `pack_price_irrelevant_p2`, `equal_packs_p2`, `payment_from_change_p2`, `purchase_from_change_p2`, `compare_sale_prices_p2`, `sum_durations_p2` (all `math.`).
- The two bank records progress `new → converted → extracted → generated`; 41/41 questions are claimed and every unit has a generator. This batch does not mark them green. Other bank entries and source paths stay unchanged.
- ป.2 maths now has 119 generators; ป.1 with 111 is the next thinnest school grade. Continue choosing usable text-layer sheets before scans within the priority grade.
- Validation: 21,909 passed, 9 skipped across the skill's integration checks, independent bank-maths solvers, safety/provenance, registry-wide golden draws, science filing, layout/count contracts and existing Primary 2 tests. The nine new sets also pass catalog checks on 300 seeds each. Every original golden record remains identical; only nine new keys are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 1 mathematics, next text-layer batch

- Continued with the thinnest school maths grade: ป.1 had 111 sets after the ป.2 batch reached 119. Read text-layer PDFs `mathematics/level/primary-1/3999-1-2564-1-3.pdf`, `4017-1-2567-2-3.pdf` and `4020-1-2567-2-3.pdf` (the latter two under the same directory).
- Reviewed every exercise page and printed key visually, extracted from the text layers, and converted 21 + 21 + 20 = 62 questions through the existing transcript interchange route. Cross-page and same-line choices were joined. Written-response problems stay one item each. No OCR or source PDF changes.
- Private extraction, review and independent SymPy verification for all 62 answers are in `_notes/primary-1-text-first/`. All 60 multiple-choice answers agree with their visually read printed keys; no source corrections were needed.
- `docs/for_admin/sheet_digestion_primary1.py` maps every item exactly once to 13 knowledge units. Reused existing generators for arithmetic, inverse comparisons and missing quantities. Added seven application-stage sets: `math.dozen_change_p1`, `math.equal_amount_total_p1`, `math.calendar_date_shift_p1`, `math.compare_spending_totals_p1`, `math.purchase_from_balance_p1`, `math.budget_conclusion_p1`, `math.length_comparison_statement_p1`.
- The three source records move to generated (21, 21, 20 items); all 62 questions are claimed and every unit has a generator. ป.1 now has 118 maths sets, compared with ป.2's 119. Continue selecting readable text-layer sheets in the thinnest grade; generated is distinct from green publication review.
- Validation: 21,942 passed, 9 skipped across the integration, independent bank-maths solvers, safety/provenance, golden draws, curriculum, filing and existing Primary 1 checks. The seven new sets separately pass 300-seed catalog checks. All 4,955 existing golden records remain identical. Ruff and whitespace checks pass. The mapping rerun is byte-for-byte idempotent and was checked to preserve additional sources and unrelated units. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Further Primary 1 text-layer papers and comprehension

- Continued with ป.1 (118 maths sets versus ป.2's 119). Digested `mathematics/level/primary-1/3993-1-2564-2-3.pdf`, `4005-1-2565-2-3.pdf`, `4011-1-2565-1-3.pdf`, and `4021-1-2567-2-2.pdf` (all under the same directory): 21 + 21 + 21 + 20 = 83 questions.
- Used existing text layers; the comprehension paper's six figure-dependent questions received a sheet-transcriber pass plus independent parent visual review. All diagrams are described and flagged in the private transcript. Objective codes are not used as exam identity tags. No OCR or PDF changes.
- Independently checked all 83 answers and all 80 MC key positions. Corrected one final-line unit typo in 4005's written answer: 53 − 42 is 11 pencils (แท่ง), whereas the key prints ปี. The correction is documented privately; source PDF bytes stay unchanged.
- `docs/for_admin/sheet_digestion_primary1_batch2.py` appends coverage to existing units, adds 13 units and accounts for all 83 items. Existing generators cover most skills, including every ordinary arithmetic item in 4011. Four actual gaps add `math.multi_dozen_total_p1`, `math.story_matches_sentence_p1`, `math.equivalent_number_forms_p1`, and `math.compare_sums_p1` in their existing unit files, with application-stage placement and adapted provenance.
- Both Primary 1 mapping scripts rerun idempotently and preserve earlier/later source claims. The four source records move to generated (21, 21, 21, 20 items); all units have generators. Generated remains separate from green publication review.
- ป.1 maths now has 122 generators. Next priority: ป.2 with 119, followed by ป.5 with 120. Across these three batches: 20 new generators, nine papers and 186 digested questions.
- Validation: 21,961 passed, 9 skipped across the integration suite, independent bank-maths checks, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 1 tests. Four new sets separately pass 300-seed catalog checks and seven independent tests. All 4,962 earlier golden records are identical; four are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 2 division, mixed operations and pictograms

- Returned to ป.2, then thinnest at 119 maths sets. Digested text-layer PDFs `mathematics/level/primary-2/4163-2-2565-2-3.pdf` and `4175-2-2567-2-3.pdf` (same directory). Both received sheet-transcriber reads and independent parent review of every page, printed key and pictogram symbol.
- 4163 has 20 MC items plus five independent written-chart subquestions → 25 digest items. 4175 has 20 MC plus one written item → 21. Total: 46 atomic items from 42 top-level questions. All 40 MC answers match printed keys; all 46 answers are independently verified and every chart dependency is retained.
- Private review and repeatable checks are under `_notes/primary-2-text-first-batch2/`. Recorded source ambiguities about complete groups versus containers, the robust ordering of 4175 Q15 under alternative interpretations, and the cupcake-unit typo in Q19. New generators use unambiguous wording; source PDF bytes stay unchanged.
- `docs/for_admin/sheet_digestion_primary2_batch2.py` appends to existing coverage, adds 20 knowledge units and maps all 46 items. Reused existing generators for skills already covered. Nine gaps add `math.unit_price_p2`, `math.quotient_remainder_story_p2`, `math.least_remainder_p2`, `math.days_to_weeks_p2`, `math.remaining_two_step_p2`, `math.grouped_sales_p2`, `math.two_purchase_total_p2`, `math.pictograph_selected_total_p2`, and `math.pictograph_matching_rows_p2` in existing curriculum files.
- The original Primary 2 mapping now uses the preserving administrative upsert, generalized with a grade argument while keeping the Primary 1 default. All four Primary 1/2 mapping scripts rerun byte-for-byte idempotently and preserve earlier/later claims.
- Both source records reach generated, with 25 and 21 items; generated remains separate from green review. ป.2 now has 128 maths sets. Next: ป.5 at 120, then ป.1 at 122. Across four batches: 29 new generators, 11 papers and 232 digest items.
- Validation: 21,997 passed, 9 skipped across integration, independent bank-maths checks, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 2 tests. New sets also pass catalog checks and 12 independent tests, including both compound-story variants and a sampler case with too few distinct remainders. All 4,966 existing golden records remain identical; nine are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 5 geometry, percentages and proportion

- Continued with ป.5, then thinnest at 120 maths sets. Digested text-layer PDFs `mathematics/level/primary-5/4703-5-2564-1-3.pdf` and `4721-5-2567-2-3.pdf` (same directory), 22 questions each. Sheet-transcriber reads were followed by parent review of every exercise/key page, the geometry diagram and complete score table.
- All 44 answers and all 40 MC positions agree with exact independent checks. Retained the outside-height geometry diagram and inclusive score boundary (45 out of 50 passes 90%). Documented the savings question's unspecified interest timing and the printed key's school model; the adapted generator instead states a year-end bonus explicitly. Private review and repeatable checks: `_notes/primary-5-text-first/`.
- `docs/for_admin/sheet_digestion_primary5.py` maps all 44 items exactly once to 21 units. Reused existing sets for skills already covered. Ten application-stage additions: `math.quadrilateral_repetition_p5`, `math.related_quad_dimensions_p5`, `math.parallelogram_land_area_p5`, `math.square_area_from_perimeter_p5`, `math.percent_pass_table_p5`, `math.monthly_savings_bonus_p5`, `math.percent_share_difference_p5`, `math.percent_remainder_share_p5`, `math.fractional_unit_price_p5`, `math.proportional_reward_difference_p5`.
- Decimal dimensions use integer tenths/hundredths; money uses integer satang or exact Fraction/Decimal. Independent tests read visible questions and use polygon area, expanded boundary sums, inverse equations and rational cross multiplication, including the inclusive threshold and early-rounding trap.
- Both records reach generated with 22 items, separate from green review. All five Primary 1/2/5 coverage scripts rerun byte-for-byte idempotently and preserve prior/later claims. No PDF, source path or LFS changes.
- ป.5 maths now has 130 sets. Next priority: ป.1 with 122, then ป.2 with 128. Across five batches: 39 new generators, 13 papers and 276 digest items.
- Validation: 22,047 passed, 9 skipped across integration, independent bank-maths tests, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 5/6 checks. New sets separately pass catalog checks and 12 independent tests. All 4,975 pre-existing golden records remain identical; ten are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 1 measurement comprehension

- Returned to ป.1, thinnest at 122 maths sets. Digested readable-text PDF `mathematics/level/primary-1/4018-1-2567-2-2.pdf`: 20 MC items. Transcript review includes every exercise page, the printed key, both scale readings, balanced and tilted pans, and both pictograms. All answers agree with the key; no unresolved issues.
- `docs/for_admin/sheet_digestion_primary1_batch3.py` maps every item exactly once, appending to earlier source claims. Eleven added knowledge units cover measurement, place value and chart skills. Reused existing generators, explicitly linking the 130 expanded-form question to the existing Primary 2 set and the original dial diagrams to the existing picture-scale set.
- Three new application sets in the existing Primary 1 measurement module: `math.measuring_tool_p1`, `math.weight_difference_pairs_p1`, `math.scale_kg_khit_p1`. Tool requirements specify flexibility and the shortest rigid instrument usable in one placement; pair-gap questions normalize kg/khit with unique differences; scale choices normalize the 10-khit boundary and remove midpoint collisions.
- The source reaches generated with 20 items, separate from green review. All six coverage scripts rerun byte-for-byte idempotently; no earlier claims are lost. Private review and repeatable checks are under `_notes/primary-1-text-first-batch3/`. No source PDFs or canonical paths changed.
- ป.1 now has 125 maths sets and remains thinnest; next is ป.2 at 128. Across six batches: 42 new generators, 14 papers and 296 digest items.
- Validation: 22,056 passed, 9 skipped across integration, independent bank-maths tests, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 1 checks. New sets separately pass 300-seed catalog checks and five independent tests, including exhaustive scale-parameter choice checks. All 4,985 earlier golden records remain identical; three are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 1 arithmetic equivalence

- Continued with ป.1, thinnest at 125 maths sets. Digested readable-text PDF `mathematics/level/primary-1/4019-1-2567-2-1.pdf`: 20 MC items, no figures. Reviewed every exercise page and the fourth-page key, retaining Q15's last choice across the page break. All 20 answers and key positions independently verified with SymPy; no discrepancies.
- `docs/for_admin/sheet_digestion_primary1_batch4.py` claims all 20 items exactly once across nine new units. Existing arithmetic, missing-addend/subtrahend and successive-subtraction sets cover twelve items. Four uncovered forms add `math.equal_sums_missing_p1`, `math.match_sum_expression_p1`, `math.missing_minuend_p1`, and `math.match_difference_expression_p1` in their existing addition/subtraction modules.
- New questions include reversed equalities, blanks in each sum position and both numeric/expression references. Equal-sum draws go beyond the existing commutative identity; matching expressions use different operands from the reference. Distractors represent incorrect inverses, copying operands and unit/ten errors. Independent tests re-solve visible questions by enumerating integer candidates or counting signed unit tokens.
- The source reaches generated with 20 items, separate from green review. All seven coverage scripts rerun byte-for-byte idempotently; all prior claims remain intact. Private verification and source records are under `_notes/primary-1-text-first-batch4/`. No PDFs or canonical paths changed.
- ป.1 now has 129 maths sets. Next priority: ป.2 with 128. Across seven batches: 46 new generators, 15 papers and 316 digest items.
- Validation: 22,073 passed, 9 skipped across integration, independent bank-maths tests, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 1 checks. Four new sets separately pass 300-seed catalog checks and five independent tests. All 4,988 earlier golden records remain identical; four are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 2 place-value differences and ordering

- Continued with ป.2, thinnest at 128 maths sets. Digested readable-text PDF `mathematics/level/primary-2/4179-2-2567-2-2.pdf`: 20 MC questions. Transcriber and parent reviewed all six pages, both abaci, underlined digit, concave polygon, solid diagrams and printed key. All 20 answers agree; Q20 choices spanning pages 4–5 remain attached to Q20.
- `docs/for_admin/sheet_digestion_primary2_batch3.py` maps every item exactly once to ten units. Existing generators cover reading/expansion, comparison (including expanded sums), ordering, polygons and solids; the object-shape recognition question reuses the existing Primary 1 set. Two gaps add `math.digit_value_difference_p2` and `math.number_between_bounds_p2` to the existing Primary 2 numbers module and application stage.
- Independent tests read visible questions, expand positional values as groups, and validate every offered choice against both strict bounds. Fixed a multiple-correct-option issue caught in testing: the bounds question uses an explicit label pool so generic numeric neighbors cannot introduce other valid interior numbers. Covers reversed order, equal digits at different positions, zero contributions and endpoints.
- The source reaches generated with 20 items, separate from green review. All eight administrative coverage scripts rerun byte-for-byte idempotently and preserve prior claims. Private review and repeatable checks: `_notes/primary-2-text-first-batch3/`. No source PDFs or canonical paths changed.
- ป.2 now has 130 maths sets; next priority is ป.1 at 129. Across eight batches: 48 new generators, 16 papers and 336 digest items.
- Validation: 22,080 passed, 9 skipped across integration, independent bank-maths tests, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 2 checks. Two new sets separately pass 300-seed catalog checks and four independent tests. All 4,992 earlier golden records remain identical; two are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 1 closest weights and incorrect comparisons

- Continued with ป.1, thinnest at 129 maths sets. Digested readable-text PDF `mathematics/level/primary-1/4006-1-2565-2-2.pdf`: 20 MC questions. Transcriber and parent reviewed every page, every figure and the shaded key on page 5 (which lacks a text layer). All twenty answers agree with the key.
- Q3 omits the direction of ordering; retained the original stem and annotated its intended descending order. Every chart row and scale is preserved, including Q12's different dial capacities and Q20's row-by-row counts 8,7,9,10,7. Parent zoom review confirms seven roundabouts; the asked swing-minus-spring difference is one. No source PDF or canonical path changed.
- `docs/for_admin/sheet_digestion_primary1_batch5.py` maps all twenty items exactly once, appending to earlier units and adding three knowledge units. Existing generators cover most skills and both charts. Two gaps add `math.closest_weight_pair_p1` and `math.false_sum_comparison_p1` in their existing measurement/comparison modules and application stages.
- Independent tests normalize weights to grams to check the uniquely closest pair, and count unit tokens to re-evaluate every offered comparison. All four operators can carry the false statement. The source reaches generated with twenty items, separate from green review. All nine mapping scripts rerun byte-for-byte idempotently; earlier claims are preserved. Private review and repeatable checks: `_notes/primary-1-text-first-batch5/`.
- ป.1 now has 131 maths sets. ป.2, ป.3, ป.4, ป.5 and ม.3 are tied at 130. Across nine batches: 50 new generators, 17 papers and 356 digest items.
- Validation: 22,093 passed, 9 skipped across integration, independent bank-maths tests, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 1 checks. Two new sets separately pass 300-seed catalog checks and four independent tests. All 4,994 earlier golden records remain identical; two are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Primary 3 money and inverse word problems

- Continued with ป.3, one of the thinnest maths grades at 130 sets. Digested readable-text PDF `mathematics/level/primary-3/4357-3-2567-2-3.pdf`: 20 MC plus two written responses, 22 atomic items. Reviewed all four pages and the complete printed MC key; every MC answer matches. Independently computed written answers: 970 baht and 40 students. Written scaffolds remain one item each, with original numbering and global digest positions 21–22.
- `docs/for_admin/sheet_digestion_primary3.py` maps all 22 items exactly once to sixteen units. Reused existing multiplication, division, baht/satang addition, change and multi-step generators. Four gaps add `math.half_then_daily_budget_p3`, `math.resale_profit_unit_price_p3`, `math.unit_price_from_balance_p3`, and `math.buy_several_satang_p3` in the existing money/multi-step modules and application stages.
- Prices with satang use integer-satang arithmetic and normalized units. Independent tests reconstruct spending and balances, enumerate selling prices satisfying total-profit constraints, and use Decimal repeated addition to check price multiplication. Explicitly cover all satang residues, including whole-baht results, and cost/profit inputs that individually have remainders but sum to an exactly divisible revenue. Source exact values and all choices are independently checked with SymPy rationals.
- The source reaches generated with 22 items, separate from green review. All ten mapping scripts rerun byte-for-byte idempotently; prior coverage remains intact. Private review and repeatable checks: `_notes/primary-3-text-first/`. No source PDF or canonical path changed.
- ป.3 now has 134 maths sets. Next thinnest: ป.2, ป.4, ป.5 and ม.3, tied at 130. Across ten batches: 54 new generators, 18 papers and 378 digest items. The full catalog now has 5,000 registered sets.
- Validation: broad integration run passed 22,106 tests with 9 skipped, including independent bank-maths, safety/provenance, golden draws, curriculum/filing contracts and existing Primary 3 tests. Final source review expanded resale draws so cost and total profit need not individually divide exactly; the combined revenue still does. After that final change, 21 focused checks (including all new sets, the remainder-specific independent test, provenance and safety) and 5,052 registry-wide checks pass. All 4,996 earlier golden records remain identical; four are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Eleven-set batch for thin Primary 4/5 maths grades

- User changed the cadence: implement about ten generators, then test and report together. This combined batch adds six ป.4 and five ป.5 sets from readable-text sources `mathematics/level/primary-4/4539-4-2567-2-3.pdf` and `mathematics/level/primary-5/4724-5-2567-2-3.pdf`: 22 and 20 questions respectively. Transcribers and parent reviewed every page; all 42 answers are independently verified.
- Primary 4 Q19 has a printed-key error: the organizer and 24 friends total 25 people, so (28,750 + 49,250)/25 = 3,120 baht, choice ก. The printed ง.3,250 divides by 24 and forgets the organizer. Preserve the original stem/choices and annotate the correction privately. All other MC answers agree with printed keys. Written answers are 2h55m and 394,000 baht. Primary 5 source wording issues (canal-name change and missing กี่) are retained with notes.
- `docs/for_admin/sheet_digestion_thin_batch11.py` maps every item exactly once across 32 new units, reusing existing generators for covered skills. Added Primary 4: `math.age_year_month_difference_p4`, `math.monthly_reading_duration_p4`, `math.average_task_duration_p4`, `math.repeated_seconds_duration_p4`, `math.reserve_half_remaining_p4`, `math.organizer_shared_cost_p4`. Added Primary 5: `math.reserve_fraction_daily_budget_p5`, `math.equal_pieces_cm_to_mm_p5`, `math.two_cuts_metres_to_cm_p5`, `math.mixed_weight_remaining_kg_p5`, `math.price_per_khit_from_grams_p5`.
- All additions are applications in existing unit files. Independent tests read visible content, use calendar.monthrange, walk month intervals, reconstruct inverse equations and use exact Decimal/Fraction units. Cover all twelve months, year/month borrowing, sequential charging, strict inclusion of the organizer and all conversion factors. All eleven coverage scripts rerun byte-for-byte idempotently and preserve earlier claims.
- Both sources reach generated with 22/20 items, separate from green review. Private source audits: `_notes/thin-maths-batch11/`. No PDFs, source paths or LFS objects changed. ป.4 increases 130→136 and ป.5 130→135. Next thinnest: ป.2 and ม.3 at 130. Across this continuation: 65 new generators, 20 papers and 420 digest items; catalog total 5,011 sets.
- Validation: all 25 focused checks pass, including 300-seed catalog checks for all eleven additions and independent visible-content solvers. One combined integration run for both completed papers passed 22,218 tests with 9 skipped, covering bank-maths, provenance/safety, golden draws, curriculum/stage/filing contracts and existing Primary 4/5/6 checks. All 5,000 earlier golden records are identical; eleven are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Twelve-set Primary 2 / Secondary 3 batch

- Continued the roughly ten-set testing/report cadence with the thinnest maths grades, ป.2 and ม.3, both at 130. Digested readable-text PDFs `mathematics/level/primary-2/4176-2-2567-2-2.pdf` (20 MC) and `mathematics/level/secondary-3/5202-3-2567-2.pdf` (40 MC). Transcribers and parent read every page, graph, circle/solid diagram, pictogram and printed key. Source computations agree with all sixty intended key positions under the documented caveats.
- Source caveats retained privately: Primary 2 Q11 calls for an instrument but prints ลิตร. Secondary 3 Q17/19 require care about hypotheses/universal claims; Q18/20 contain two mathematically true statements, with the named theorem supplying the intended key; Q26 relies on implicit regularity; Q30's square base follows from equal-sided cyclic-base assumptions; Q31/32 omit π and the key uses 22/7. These are source quality flags, separate from coverage. New generators state their conditions and do not copy ambiguous prompts unchanged.
- `docs/for_admin/sheet_digestion_p2_m3_batch12.py` claims all sixty items exactly once, adding 39 units and appending two existing chart units. Reused covered generators. Added Primary 2: `math.mixed_length_statement_p2`, `math.capacity_litre_ml_comparison_p2`. Added Secondary 3: `math.system_solution_count_m3`, `math.system_basket_target_m3`, `math.two_rate_allocation_m3`, `math.pyramid_surface_from_edge_m3`, `math.cone_volume_from_slant_m3`, `math.hemisphere_from_sphere_area_m3`, `math.hemisphere_radius_from_volume_m3`, `math.square_pyramid_volume_from_slant_m3`, `math.equilateral_pyramid_base_from_volume_m3`, `math.tangent_chord_angle_m3`.
- Independent tests use matrix ranks, price enumeration, exact inverse balances, Heron face area, height enumeration, hemisphere integration and unit-circle dot products. π and rounding conventions are explicit; Fraction and Decimal avoid binary floating-point answers. New pyramid tests also verify that real solids with the stated dimensions exist.
- Both records reach generated with 20/40 items, separate from green review; flagged source questions remain available for a quality pass. All twelve coverage scripts rerun byte-for-byte idempotently and preserve prior claims. Private review/repeatable checks: `_notes/p2-m3-batch12/`. No PDF bytes, source paths or LFS objects changed.
- ป.2 increases 130→132; ม.3 increases 130→140. Next thinnest: ป.1 with 131 sets. Across this continuation: 77 new generators, 22 papers and 480 digest items; full catalog 5,023 sets.
- Validation: all 26 focused checks pass, including 300-seed catalog checks for all twelve additions and independent visible-content solvers. One combined integration run for both completed papers passed 22,219 tests with 9 skipped, covering bank-maths, provenance/safety, golden draws, curriculum/stage/filing contracts and existing Primary 2 / Secondary 3 checks. All 5,011 earlier golden records are identical; twelve are added. Ruff and whitespace checks pass. Existing PDF smoke-test warnings concern unavailable Thai glyphs in the test environment.

### 2026-11-16 — Thirteen-set Primary 1–3 comprehension batch

- Continued the requested cadence of about ten additions before combined checks/reporting, starting with the thinnest grade, ป.1 (131). Completed readable-text papers `mathematics/level/primary-1/3994-1-2564-2-2.pdf`, `mathematics/level/primary-2/4158-2-2564-1-2.pdf` and `mathematics/level/primary-3/4358-3-2567-2-2.pdf`: twenty MC questions each. A final coverage pass found the daily-activity skill, bringing the batch from twelve to thirteen additions.
- Transcribers reviewed all exercise/key pages; parent reviewed all seventeen rendered pages, including clocks, scales, balances, patterns, every denomination, all eight ledger rows, and image-only shaded keys. Sixty intended answers agree with independent exact computations. P1 Q15's `40 = 20 + 20` is true arithmetic but not canonical tens/ones expanded form; the transcript flags this distinction and the new generator states it explicitly. Objectives remain parenthesized metadata; school instructions are comments. No PDF bytes or canonical paths changed.
- `docs/for_admin/sheet_digestion_primary123_batch13.py` claims all sixty items exactly once, appending sources to existing units and adding nineteen units. All thirteen coverage scripts rerun byte-for-byte idempotently. The three records reach generated with twenty items each, separate from green publication review. Private source review and repeatable computations: `_notes/primary123-batch13/`.
- Added ป.1: `math.expanded_form_judgement_p1`, `math.place_value_statement_p1`, `math.length_order_names_p1`. Added ป.2: `math.colloquial_clock_p2`, `math.clock_hands_from_hour_p2`, `math.clock_period_to_24h_p2`, `math.calendar_event_month_p2`, `math.daily_schedule_activity_p2`, `math.pattern_changing_attribute_p2`. Added ป.3: `math.money_purse_comparison_p3`, `math.money_odd_purse_p3`, `math.satang_ledger_query_p3`, `math.purchase_sentence_models_p3`. Reused existing generators for ordinary counting, comparisons, shapes, charts and arithmetic patterns. Every addition is in an existing curriculum unit module and application stage.
- Independent visible-content tests use digit strings, clock angles, datetime, Decimal repeated sums, frequency counting and SymPy expression evaluation. They test every time/lookup/ledger/model branch, all twenty-four whole hours and every offered statement/expression where alternative valid choices could occur. New time stems state periods precisely; activity questions provide an explicit daily schedule; money uses exact integer satang.
- Counts: ป.1 131→134, ป.2 132→138, ป.3 134→138. Next thinnest: ป.1 (134), then ป.5 (135) and ป.4 (136). Across this continuation: ninety new generators, twenty-five papers, 540 digest items; full catalog 5,036 sets. Knowledge validation reports 769 units across 447 topic files, zero problems. All 8,685 bank records remain present; only the three selected records gain item counts and generated stages. All 5,023 earlier golden records, seed lists and retirement state are preserved.
- Validation: all 26 focused checks pass, including independent solvers and 300-seed catalog checks for thirteen additions. One combined run for all three completed papers passed 22,383 tests, 9 skipped, in 210.96 seconds, covering integration, bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 1–3 tests. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Twelve Primary 1 reasoning sets from a complete text-layer paper

- Continued with ป.1, thinnest at 134 maths sets, using readable-text `mathematics/level/primary-1/10257-LPMC-Math-G1-No26-2568.pdf`. This Primary 1 competition source has thirty questions on PDF pages 2–13 and no printed key. A transcriber and parent reviewed all thirteen pages, every option and every figure. Thirty answers are independently computed; no material is omitted and PDF bytes/path are unchanged.
- Source interpretation notes remain private: Q6 intends three positive allocations but allows seven if zero shares are admitted; Q17 has three globally possible rankings but only one printed valid choice; Q22 intends four per small square rather than shared-edge counting; Q30 follows the conventional constant/steadily increasing difference rules. New prompts explicitly require positive shares, ask to select a compatible ranking and make segment/path data visible. No green publication status is asserted.
- `docs/for_admin/sheet_digestion_primary1_reasoning12.py` claims all thirty items once across 29 units. Existing generators cover the other arithmetic, pack-price, equal-cell counting, shape and pattern procedures; the second-difference procedure reuses the existing general sequence generator. All fourteen coverage scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation reports 798 units across 448 topic files and zero problems. The source reaches generated with thirty items, separate from quality review. Source computations and parent review: `_notes/primary1-reasoning12/`.
- Added `math.block_rotation_p1`, `math.ordered_sharing_p1`, `math.grid_relative_position_p1`, `math.pair_absence_p1`, `math.balance_ball_swaps_p1`, `math.overlap_circle_sums_p1`, `math.race_constraints_p1`, `math.seven_segment_removal_p1`, `math.grid_path_check_p1`, `math.digit_clues_p1`, `math.knockout_matches_p1`, `math.reverse_double_balance_p1`. Each lives in its existing curriculum unit module and application stage. The position generator retains the original front/back and left/right inequalities, including the requirement for people on all four sides.
- Independent visible-content tests use gcd, combinations, numbered-grid reconstruction, legal-swap BFS, exhaustive circle/digit solutions, all race permutations, segment-set subtraction, path endpoints, round-by-round tournament simulation and forward balance enumeration. The grid covers all sixteen combinations of 4/5 rows, 4/5 columns and two inequality directions. Source checks use exact SymPy and explicit figure matrices/paths. Initial checks caught coinciding grid distractors; the final source-faithful inequality model has three distinct reflected-position distractors.
- ป.1 increases 134→146. Next thinnest: ป.5 (135), then ป.4 (136), then ป.2/ป.3 (138). Across this continuation: 102 new generators, twenty-six papers and 570 digest items; full catalog 5,048 sets. All 5,036 earlier golden records, seed lists and retirement state are unchanged. All 8,685 bank records remain present; only this source gains item/stage fields.
- Validation: final focused checks pass all 24 tests, including independent answers and 300-seed catalog checks for twelve additions. One combined integration run passed 22,309 tests, 9 skipped, in 208.37 seconds, including bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 1 checks. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings are pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Ten Primary 5 proportion, percent and chart models

- Continued with ป.5, thinnest at 135 maths sets, using readable-text `mathematics/level/primary-5/4722-5-2567-2-2.pdf`: twenty MC questions. A transcriber and parent reviewed all six pages, every fraction expression, both complete graphs and the printed key. All twenty answers independently agree with the key. PDF bytes/path and earlier references are unchanged.
- Source exact values are preserved: Q3 325/8 minutes, Q11 340/9 percent, Q13 280/11 percent and Q16 3540000/89 baht. Q16 gives no rounding rule, so retain its exact expression. Source wrong options repeat numeric values in Q1/4/12/14; private transcript preserves them, while new generators offer four mathematically distinct values. Bars male 45,23,19,56 and female 22,33,27,14; temperatures 26,24,26,29,30 at 02/04/06/08/10. Every chart value is retained; new prompts provide labelled data tables.
- `docs/for_admin/sheet_digestion_primary5_models10.py` maps all twenty questions once, appending existing units and adding ten units. All fifteen coverage scripts rerun byte-for-byte idempotently. Knowledge validation: 808 units across 449 topic files, zero problems. The source reaches generated with twenty items, separate from green publication review. Private source verification and parent notes: `_notes/primary5-models10/`.
- Added `math.proportion_sentence_p5`, `math.fraction_decimal_to_percent_p5`, `math.percent_expression_comparison_p5`, `math.percent_part_sentence_p5`, `math.percent_remainder_sentence_p5`, `math.profit_sale_sentence_p5`, `math.profit_rate_sentence_p5`, `math.original_from_discount_sentence_p5`, `math.cost_from_loss_sentence_p5`, `math.double_bar_summary_p5`. All are in existing unit modules and application stage. Existing generators cover part-to-whole percentages and line-graph extrema/range.
- Independent tests evaluate all offered expressions with exact SymPy and verify inverse defining equations, checking uniqueness by numeric meaning. Fraction/Decimal tests cross-check conversion, chart tests reconstruct both data series, and all semantic branches are exercised. A regression preserves the source's noninteger inverse-loss cost. The first catalog checks found a length cue in remainder-quantity expressions; final alternatives use comparable calculation structures with sign, inversion and base mistakes.
- ป.5 increases 135→145. Next thinnest: ป.4 (136), then ป.2/ป.3 (138). Across this continuation: 112 new generators, twenty-seven papers, 590 digest items; full catalog 5,058 sets. All 5,048 earlier golden hashes, seed lists and retirement state are unchanged. All 8,685 bank records remain; only the selected source gains item/stage fields.
- Validation: the broad integration run passed 22,355 tests, 9 skipped, in 206.74 seconds, including bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 5/6 checks. Final review identified the rare chart case of equal series totals with every selected-series count equal; added a distinct partial-total mistake and a forced regression to guarantee enough choices. After that correction, all 42 targeted checks and all 5,110 registry-wide checks pass. All 5,048 earlier golden records remain identical. Ruff/whitespace checks pass; PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Eleven Primary 4 time and symbolic-model sets

- Continued with ป.4, thinnest at 136 maths sets, using readable-text `mathematics/level/primary-4/4540-4-2567-2-2.pdf`: twenty MC questions. A transcriber and parent reviewed all six pages, every clock alternative, all six training rows, all six bus rows, every symbolic expression/story and the printed key. All twenty independently computed answers agree with the key. No item or figure is omitted; source PDF bytes/path are unchanged.
- Source conventions remain explicit: Q3 includes both 2 and 22 July (21 days); Q4 uses a conventional 52-week year (1.5 years→78 weeks); Q6 supplies 30 days/month; Q10 assumes next-morning arrival (19:25→09:15, 13h50m); Q20 is exact 232615/2 baht with no rounding instruction. New generators state inclusive endpoints, approximate-unit conventions, arrival days and strict-before cutoffs. Original wrong-story numeric duplicates are preserved privately; new alternatives are mathematically distinct.
- `docs/for_admin/sheet_digestion_primary4_models11.py` claims all twenty items exactly once, adding fifteen units and appending an existing elapsed-time unit. All sixteen coverage scripts rerun byte-for-byte idempotently. Knowledge validation: 823 units across 449 topic files, zero problems. The source reaches generated with twenty items, separate from green publication review. Private source verification/parent notes: `_notes/primary4-models11/`.
- Added `math.clock_hands_from_minutes_p4`, `math.inclusive_date_weeks_p4`, `math.approximate_months_days_p4`, `math.fractional_year_weeks_p4`, `math.schedule_duration_p4`, `math.departure_cutoff_p4`, `math.add_sub_sentence_p4`, `math.remaining_share_sentence_p4`, `math.quotient_then_add_sentence_p4`, `math.pack_unit_price_sentence_p4`, `math.related_story_for_sentence_p4`. The final coverage review added the explicit fractional-year/week conversion, bringing the batch from ten to eleven. Every key is in an existing unit module and application stage; covered direct-clock, ordinary unit, travel, product-plus-fee and shortfall procedures reuse existing sets.
- Independent visible-content tests use clock angles, datetime dates/intervals, repeated unit groups, rational fractions, strict departure comparisons, inverse equations, repeated revenue sums, exact expression evaluation and semantic evaluation of every story. Tests cover both duration units, both add/subtract models, both story families, all twenty-four clock hours and all three year fractions. Cutoff cases always include an exactly-on-threshold distractor; arrival annotations are checked. A regression preserves the inclusive source interval and fractional sharing result.
- ป.4 increases 136→147. Next thinnest: ป.2/ป.3 (138), then ป.6/ม.3 (140). Across this continuation: 123 new generators, twenty-eight papers, 610 digest items; full catalog 5,069 sets. All 5,058 earlier golden records, seed lists and retirement state are unchanged. All 8,685 bank records remain present; only this source gains item/stage fields.
- Validation: all 23 focused checks pass, including independent solvers, the source regression and 300-seed catalog checks for eleven additions. One combined integration run passed 22,385 tests, 9 skipped, in 208.68 seconds, including bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 4 checks. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Ten Primary 2/3 arithmetic and measurement sets

- Continued with ป.2/ป.3, tied thinnest at 138 maths sets, using readable-text `mathematics/level/primary-2/4180-2-2567-2-1.pdf` and `mathematics/level/primary-3/4352-3-2565-1-2.pdf`: twenty MC questions each. Transcribers and parent reviewed all ten pages, every alternative, raw data mark, table, picture and printed key, including the image-only Primary 3 key. All forty intended answers independently agree with the keys. No item or figure is omitted and PDF bytes/canonical paths are unchanged.
- Primary 2 Q15's continued third option is preserved. Primary 3 animal symbols are 5,4,3,6,5 with scale2; raw fruit counts 3,2,1,4; pet picture counts 4,7,5,3. The full schedule and all original table alternatives are retained. Q9 has two equal wrong values (10ขีด=1kg); Q10's platform-scale choice is conventional because basket mass/capacities are unstated. No artificial capacity constraint is added. Intended answers remain separate from publication quality; no green status is asserted.
- `docs/for_admin/sheet_digestion_primary23_batch10.py` claims all forty questions exactly once across twenty units. All seventeen coverage scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 843 units across 453 topic files, zero problems. Both sources reach generated with twenty items each. Private source checks and parent review: `_notes/primary23-batch10/`.
- Added ป.2: `math.match_three_digit_sum_p2`, `math.balance_three_digit_sums_p2`, `math.match_three_digit_difference_p2`, `math.balance_three_digit_differences_p2`. These address three-digit ranges while retaining earlier Primary 1 two-digit generators unchanged. Added ป.3: `math.activity_time_lookup_p3`, `math.weight_comparison_statement_p3`, `math.weight_estimation_error_p3`, `math.capacity_comparison_statement_p3`, `math.capacity_estimation_error_p3`, `math.share_decimal_litres_p3`. Every key is in an existing unit module and application stage; covered arithmetic, pictographs, raw-data tables, scales/tools and unit basics reuse existing sets.
- Independent visible-content tests solve both-sided equations symbolically, evaluate all expressions and verify operand bounds, parse schedules with datetime, normalize weights with Fraction, and use Decimal for capacity comparisons/sharing. Every offered comparison is checked. Tests cover both directions, under/over-estimates, gram and kg/gram answers, all five activity lookups and whole/fractional litre totals. Source regressions preserve 7700g/700g weight errors, 250ml sharing and 200ml capacity error. Distractor constructions guarantee distinct values without changing shared tables or earlier seeded draws.
- ป.2 increases 138→142; ป.3 increases 138→144. Next thinnest: ป.6/ม.3 (140), then ป.2 (142). Across this continuation: 133 new generators, thirty papers, 650 digest items; full catalog 5,079 sets. All 5,069 earlier golden records, seed lists and retirement state are unchanged. All 8,685 bank records remain; only the two selected papers gain item/stage fields.
- Validation: all 21 focused checks pass, including independent solvers, original-unit regressions and 300-seed catalog checks for ten additions. One combined integration run passed 22,494 tests, 9 skipped, in 208.53 seconds, covering bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 2/3 tests. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Ten Primary 6 ratio, pattern and volume models

- Continued with ป.6, tied thinnest with ม.3 at 140 maths sets, using readable-text papers `mathematics/level/primary-6/4904-6-2567-2-2.pdf` and `mathematics/level/primary-6/4907-6-2567-2-2.pdf`: twenty MC items each. Transcribers and parent reviewed all twelve pages, every option, shaded shape, pie label, net and printed key. All forty intended answers agree with independent checks. No PDF bytes, canonical paths or earlier references changed.
- Source caveats remain private: 4904 Q13/Q14/Q16 have exact noninteger results1175/6baht,2100/31%,174000/17baht; Q15 mixes interest percentage and baht wording. 4907 Q7 uses an intended product pattern; Q14 requires distinguishing the elongated pictured prism while acknowledging cube/prism taxonomy; Q18 gives width7/5cm after5m→500cm; Q20 retains unusually thick300cm wood and costs3600baht. New generators state pattern rules, simple-interest assumptions and units explicitly. Generated records coverage, separate from publication quality; no green review is asserted.
- `docs/for_admin/sheet_digestion_primary6_batch10.py` claims all forty items exactly once across 33 units. All eighteen mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 876 units across 460 topic files, zero problems. Both papers reach generated with twenty items. Private source review and repeatable answer checks: `_notes/primary6-batch10/`.
- Added `math.non_equivalent_ratio_p6`, `math.principal_interest_ratio_p6`, `math.calendar_percent_sentence_p6`, `math.gcd_lcm_product_model_p6`, `math.quadratic_product_pattern_p6`, `math.axial_cylinder_section_p6`, `math.box_volume_sentence_p6`, `math.cube_litres_sentence_p6`, `math.box_dimension_sentence_p6`, `math.mixed_box_cost_sentence_p6`. All are application-stage additions in existing unit modules. Other procedures reuse covered generators; no existing table or seeded generator is widened.
- Independent visible-content tests check cross products, hypothetical principal/interest balances, exact expression values, SymPy GCD/LCM and positive roots, polygon area and inverse unit equations. Every offered alternative is checked. Both GCD/LCM contexts and both inverse-dimension modes are exercised. A forced (6, 10, 4) box regression handles coincident wrong values and guarantees enough distinct choices. All 22 focused checks pass, including 300-seed catalog checks for all ten additions.
- ป.6 increases 140→150. Next thinnest: ม.3 (140), then ป.2 (142). Across this continuation: 143 new generators, 32 papers, 690 digest items; full catalog 5,089 sets. All 5,079 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly two gain item/stage fields.
- Validation: the combined integration run passed 22,487 tests, 9 skipped, in 210.62 seconds, including bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 5/6 checks. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-16 — Eleven Secondary 3 inequality and quadratic models

- Continued with ม.3, thinnest at 140 maths sets, using readable-text paper `mathematics/level/secondary-3/5196-3-2564-1.pdf`: forty MC questions. Transcriber and parent reviewed all eight pages, every option, numberline, fraction/radical and the forty image-key marks. Q39 mixed numbers were checked again at larger scale. All intended key positions agree with independent computations under the caveats below. No PDF bytes, canonical path or earlier references changed.
- Source Q13 has exact positive integer solutions7,8: both B(>6) and C(<14) are true. Q15 gives S>15 but all four printed lower bounds are entailed; B is strongest. Both are flagged privately, preserving original choices and intended keys. Q37 rejects algebraic root1 because age five years ago would be negative; valid age10. Q39 choices are mixed numbers, sum−16/3. New generators state age domains and ask for exact extrema; area bounds use positive real dimensions and the greatest universal lower boundary. Generated is coverage, separate from green publication approval.
- `docs/for_admin/sheet_digestion_secondary3_batch11.py` claims all forty questions exactly once across 21 units. All nineteen mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 897 units across 463 topic files, zero problems. The paper reaches generated with forty items. Private source checks/review: `_notes/secondary3-batch11/`.
- Added `math.inequality_representation_m3`, `math.age_constraint_m3`, `math.rectangle_area_bound_m3`, `math.factor_cube_identity_m3`, `math.factor_fourth_power_m3`, `math.quadratic_standard_form_m3`, `math.quadratic_dimension_m3`, `math.quadratic_past_age_m3`, `math.quadratic_number_relation_m3`, `math.quadratic_root_relation_m3`, `math.perpendicular_travel_m3`. All are in existing unit modules and application stage. Ordinary linear solving, integer counts and quadratic roots reuse existing generators; no earlier set or shared table is widened.
- Independent tests inspect visible choices and use exact interval semantics, age enumeration, polynomial identities/degree/coefficients, symbolic limits, inverse area/age equations, root reconstruction and squared distance. Every offered alternative is checked. All semantic modes are exercised, including six numberline/verbal representation cases. Forced regressions cover duplicate false values in past-age and both root-relation contexts. All 25 focused checks pass, including 300-seed catalog checks for eleven additions.
- ม.3 increases 140→151. Next thinnest: ป.2 (142), then ป.3 (144). Across this continuation: 154 new generators, 33 papers, 730 digest items; full catalog 5,100 sets. All 5,089 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly one gains item/stage fields.
- Validation: the combined integration run passed 22,474 tests, 9 skipped, in 232.55 seconds, covering bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Secondary 3 tests. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-17 — Nine Primary 2/3 measurement and chart sets

- Continued with ป.2, thinnest at 142 maths sets, and ป.3, next at 144. Completed readable-text papers `mathematics/level/primary-2/4152-2-2564-2-2.pdf` and `mathematics/level/primary-3/4354-3-2565-1-3.pdf`, twenty MC questions each. Transcribers and parent reviewed all eleven pages, every option, ruler endpoint, route label, graph tick, container equivalence, seven-day pictograph and both image-only keys. No PDF bytes, canonical paths or earlier references changed.
- Primary 2 Q11 has two false choices A/B; intended key B remains with a quality flag. Q13 dry-bucket selection and Q14 smallest-bottle choice are conventional because calibration/capacities are unstated. Q15 coarse-pieces/heaped rule is retained as the source classroom convention. New generators state tool equivalences/capacity and the activity's measuring rule; volume questions have exactly one false choice and balanced relational wording. Chart symbols Mon–Sun are3,7,4,5,2,3,5 at10 each; new pair-target charts ensure a globally unique pair. Primary 3 Q3's cross-year bank balances can double-count; intended29400 is preserved privately, without assuming separate deposits. New revenue questions use distinct days. Generated records coverage, separate from publication review.
- `docs/for_admin/sheet_digestion_primary23_nine.py` maps all forty items exactly once across 22 units. All twenty mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 919 units across 465 topic files, zero problems. Both papers reach generated with twenty items each. Private source checks/review: `_notes/primary23-nine/`.
- Added Primary 2: `math.round_trip_metres_p2`, `math.volume_comparison_statement_p2`, `math.container_equivalence_p2`, `math.dry_measure_method_p2`, `math.pictograph_pair_target_p2`, `math.pictograph_extreme_amount_p2`. Added Primary 3: `math.comparison_amount_large_p3`, `math.three_revenues_large_p3`, `math.mixed_length_result_p3`. Nine useful gaps satisfy the roughly ten-set cadence; covered procedures reuse existing generators. All new keys live in existing unit modules and application stage, preserving old draws/tables.
- Independent visible-content tests check every alternative with rational unit equivalences, semantic comparisons, exhaustive chart pairs, inverse equations and mixed-unit normalization. Cover both extrema/materials, all three container relations, all four comparison wordings and all eight unit/operation/carry-borrow branches. A forced equal-revenue regression checks that partial totals leave enough distinct distractors. Source regressions preserve1578m round trip, two false source statements,830cm sum and360cm borrowing. All 20 focused checks pass, including 300-seed catalog checks for nine additions.
- ป.2 increases 142→148; ป.3 increases 144→147. Next thinnest: ป.5 (145), then ป.1 (146). Across this continuation: 163 new generators, 35 papers, 770 digest items; full catalog 5,109 sets. All 5,100 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly two gain item/stage fields.
- Validation: the combined integration run passed 22,621 tests, 9 skipped, in 219.41 seconds, covering bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 2/3 tests. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-17 — Eleven Primary 5 decimal and fraction expression sets

- Continued with ป.5, thinnest at 145 maths sets, using readable-text papers `mathematics/level/primary-5/4723-5-2567-2-1.pdf` and `mathematics/level/primary-5/4725-5-2567-2-2.pdf`: twenty MC items each. Transcribers and parent reviewed all ten pages, every option, fraction/mixed number, decimal, bracket, rounding directive, geometry diagram/lattice/angle label and both printed keys. All intended answers agree with independent computations. No PDF bytes, canonical paths or earlier references changed.
- Decimal exacts: Q19 26.202→26.20 at2dp; Q20 523.4800→523.5 at1dp. No extra source rounding is imposed. New draws use exact Fraction results and round only at the end under an explicit half-up rule; regressions include (13.85÷3)×3.3=15.235→15.24 and the source values. Geometry notes preserve rectangle adjacent-side perpendicularity without assuming perpendicular diagonals; Q16's OQ lattice vector parallels AB; Q17/18 alternate-position names do not require parallelism; Q20's c=h is only a special90degree case, not a general identity. Coverage is separate from green publication review.
- `docs/for_admin/sheet_digestion_primary5_eleven.py` maps all forty questions exactly once across 23 units. All twenty-one mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 942 units across 470 topic files, zero problems. Both papers reach generated with twenty items each. Private source review/repeatable checks: `_notes/primary5-eleven/`.
- Added `math.decimal_three_place_addsub_p5`, `math.decimal_bracket_calculation_p5`, `math.decimal_round_expression_p5`, `math.fraction_comparison_statement_p5`, `math.fraction_expression_extreme_p5`, `math.fraction_story_sentence_p5`, `math.fraction_discount_sentence_p5`, `math.length_equivalence_statement_p5`, `math.odd_length_equivalence_p5`, `math.length_rate_sentence_p5`, `math.khit_cost_sentence_p5`. All live in existing unit modules and application stage. Existing generators cover basic products/division, simple conversions and geometry. No prior set or shared table is widened.
- Independent visible-content tests check every offered alternative using exact expressions, inverse unit equations, semantic story operations and distance to neighbouring rounding outcomes. Cover all eight bracket patterns, both precisions, four comparison symbols, both extrema, all four story operations and every odd-length unit. The odd-length task intentionally has three equivalent wrong values; other numeric choices are distinct where applicable. All 24 focused checks pass, including 300-seed catalog checks for eleven additions.
- ป.5 increases 145→156. Next thinnest: ป.1 (146), then ป.3/ป.4 (147). Across this continuation: 174 new generators, 37 papers, 810 digest items; full catalog 5,120 sets. All 5,109 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly two gain item/stage fields.
- Validation: the combined integration run passed 22,615 tests, 9 skipped, in 219.36 seconds, covering bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 5/6 tests. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-17 — Nine Primary 1/3 pattern and place-value sets

- Continued with ป.1, thinnest at 146 maths sets, and ป.3, tied next with ป.4 at 147. Completed readable-text papers `mathematics/level/primary-1/4009-1-2565-2-2.pdf` and `mathematics/level/primary-3/4355-3-2565-1-2.pdf`: twenty MC items each. Transcribers and parent reviewed all ten pages, every option, pattern icon/colour/size, underline and both image keys. No PDF bytes, canonical paths or earlier references changed.
- Source flags remain private: P1 Q5 key A assumes only shape changes; B also changes shape but changes size too. New prompts require exactly one changing attribute. P3 Q3 has both > and ≠ true (50405 vs50205), with intended > retained. Q7 A/B/D all sum82916 but only A is canonical place-value expansion. New statements have exactly one true choice and canonical prompts state one digit-value term per place. Maths-content alternatives preserve the intentionally equal-value noncanonical traps without prose rewriting. Q16 road-tool selection is conventional because length/range are unstated. Coverage remains separate from green publication review.
- `docs/for_admin/sheet_digestion_primary13_nine.py` maps all forty items exactly once across 20 units: eleven new and nine reused. Foundational tool/length questions append to existing lower-grade units with the same procedures. All twenty-two mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation: 953 units across 471 topic files, zero problems. Both papers reach generated with twenty items. Private checks/review: `_notes/primary13-nine/`.
- Added Primary 1: `math.unit_step_sequence_choice_p1`, `math.single_attribute_pattern_p1`. Added Primary 3: `math.digit_place_value_pair_p3`, `math.canonical_expansion_p3`, `math.expanded_comparison_statement_p3`, `math.order_large_sequence_p3`, `math.bracket_missing_number_p3`, `math.longer_than_reference_p3`, `math.length_estimation_error_p3`. Nine useful gaps complete the roughly ten-set batch; all other procedures reuse existing generators. All additions live in existing unit files and application stage; no earlier draws/tables are widened.
- Independent tests inspect every visible alternative via finite differences, attribute changes, positional digits, canonical term multisets, exact expressions, sorted permutations, inverse equations and rational units. Cover both directions, all three attributes, every digit position and zero/nonzero, all four comparison signs, both full-order directions, all three box layouts and all four error direction/size cases. Strict length thresholds include an exactly equal distractor. A forced one-centimetre borrowing regression checks enough distinct choices. Source regressions retain multiple true signs, equal-value noncanonical sums, missing1200 and error75cm. All 20 focused checks pass, including 300-seed catalog checks for nine additions.
- ป.1 increases 146→148; ป.3 increases 147→154. Next thinnest: ป.4 (147), then ป.1/ป.2 (148). Across this continuation: 183 new generators, 39 papers, 850 digest items; full catalog 5,129 sets. All 5,120 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly two gain item/stage fields.
- Validation: the combined integration run passed 22,708 tests, 9 skipped, in 216.47 seconds, covering bank maths, provenance/safety, every golden draw, curriculum/stage/filing contracts and existing Primary 1/3 tests. All 57 pre-existing units in changed knowledge files preserve their metadata, earlier sources and coverage references. Ruff and whitespace checks pass. The 33 PDF smoke-test warnings concern pre-existing missing Thai glyphs in the test font.

### 2026-11-17 — Eleven Primary 4 model and geometry-summary sets

- Continued with ป.4, thinnest at 147 maths sets, using readable-text papers `mathematics/level/primary-4/4537-4-2565-1-2.pdf` and `mathematics/level/primary-4/4543-4-2567-2-2.pdf`, twenty MC questions each. Transcribers and parent reviewed all eleven pages, every option, line/angle symbol, chart/table value and both keys. Q11's small arrow in4537 was rechecked at3x: C has one head, not two, so only D is correct. No PDF bytes, canonical paths or earlier references changed.
- Source flags retained privately:4537 Q17 requires exactly-one-pair and nonsquare conventions; Q19 sums12 absence-events, not necessarily distinct students; Q20 uses only the supplied historical moon counts.4543 Q13 has multiple false/notation-problematic claims (line as arm, whole angle as vertex, hat notation on a point). Printed A is preserved with an ambiguity flag. Rectangle diagonal perpendicularity is special to squares; new dimensions exclude squares explicitly. Both complete charts and all18 height-table cells are retained. Intended keys agree with independent checks under those caveats; generated is coverage, separate from green publication review.
- `docs/for_admin/sheet_digestion_primary4_eleven.py` claims all forty items exactly once across18 new units. All twenty-three mapping scripts rerun byte-for-byte idempotently and preserve earlier claims. Knowledge validation:971 units across479 topic files, zero problems. Both papers reach generated with twenty items. Private source review/repeatable checks: `_notes/primary4-eleven/`.
- Added `math.canonical_expansion_millions_p4`, `math.rounding_statement_p4`, `math.large_addsub_sentence_p4`, `math.discount_fee_sentence_p4`, `math.product_model_statement_p4`, `math.line_notation_p4`, `math.plane_surface_model_p4`, `math.rectangle_property_statement_p4`, `math.square_summary_statement_p4`, `math.three_series_chart_summary_p4`, `math.selected_columns_row_max_p4`. All are in existing unit files and application stage. Existing reading, angle, opposite-side and basic chart generators are reused; no old generator/table is widened.
- Independent visible-content tests inspect every alternative with rational expressions, nearest-multiple distances, repeated products, directed endpoint semantics, coplanarity, SymPy polygons/segments and full chart/row reconstruction. All modes are covered. Selected-category questions keep the irrelevant full-row maximum different and offer only rows present in the table. Square draws avoid the area/perimeter coincidence at side4. Maths content preserves equal-value noncanonical expansion traps. All22 focused checks pass, including300-seed catalog checks for eleven additions.
- ป.4 increases147→158. Next thinnest: ป.1/ป.2 (148), then ป.6 (150). Across this continuation:194 new generators,41 papers,890 digest items; full catalog5,140 sets. All5,129 previous golden records, seeds and retirement state remain identical. All8,685 bank records remain; exactly two gain item/stage fields.
- Validation: 22 focused checks passed. Broad integration: 22,681 passed, 9 skipped, 33 existing font warnings in 214.98 s. Ruff and whitespace checks pass. Earlier golden draws remain unchanged.

### 2026-11-17 — Nine Primary 2 calendar and measurement sets

- Continued at the thinnest levels, ป.1 and ป.2 (148 each), with readable-text papers `mathematics/level/primary-1/4012-1-2565-1-2.pdf`, `mathematics/level/primary-2/4170-2-2565-1-2.pdf` and `mathematics/level/primary-2/4167-2-2565-2-2.pdf`. All sixty MC questions are transcribed, independently checked, converted and mapped. Transcribers and parent reviewed all fifteen pages, every option, diagram, clock, underline and image key. PDF bytes and canonical paths are unchanged.
- All twenty Primary 1 procedures reuse existing generators. Nine useful Primary 2 gaps complete these papers: `math.month_ordinal_p2`, `math.month_pair_days_p2`, `math.half_metre_p2`, `math.unit_quantity_p2`, `math.calibrated_volume_tools_p2`, `math.weighing_tool_precision_p2`, `math.weight_threshold_p2`, `math.weight_extreme_p2`, `math.repeating_colour_pair_p2`. All live in existing unit modules and application stage. No older draws or tables are widened.
- Source caveats remain private: 4012 Q6 requires canonical expansion despite three true equalities; Q12 requires the matching story operands despite two sums equal to 14. 4170 Q9/Q11 use routine assumptions; existing generators give explicit schedules. 4167 Q6/Q20 lack dimensions/masses; Q12 has no quantity/range/protocol to exclude measuring spoons; Q13 names a litre vessel, not merely the unit; Q14/Q15 rely on the classroom dry/liquid and heaped-coarse conventions; Q16 lacks range and precision. New tasks supply explicit measurements, calibration and instrument requirements. Strict weight thresholds retain two equal-to-boundary distractors with exactly one correct alternative. Private records and repeatable checks: `_notes/primary2-nine/`.
- `docs/for_admin/sheet_digestion_primary2_nine.py` claims all sixty items exactly once, adding ten knowledge units and preserving earlier claims. All 173 pre-existing Primary 1/2 units preserve their metadata, sources and coverage references. All twenty-four mapping scripts rerun byte-for-byte idempotently. Knowledge validation: 981 units in 479 topic files, zero problems. All three papers reach generated, denoting coverage separately from green publication review.
- All 18 focused checks pass, including 300-seed catalog checks for nine additions and independent visible-choice checks with exhaustive two-colour assignments, calendar dates, rational half-unit conversions, dimensional families, capacity/resolution inequalities and normalized mass. Both month/name directions, leap/non-leap February, strict heavier/lighter and maximum/minimum modes are covered. Scale labels and row order vary independently; tests cover every correct label at each resolution. All 5,140 earlier golden records, seeds and retirement state remain identical. All 8,685 bank records remain; exactly three gain item/stage fields.
- ป.2 increases 148→157; ป.1 remains 148 because its paper's procedures are already covered. Next thinnest: ป.1 (148), then ป.6 (150). Across this continuation: 203 new generators, 44 papers, 950 digest items; full catalog 5,149 sets.
- Validation: all 18 focused checks passed. Final integration: 22,790 passed, 9 skipped, 33 pre-existing font warnings in 227.95 s. Ruff and whitespace checks pass. All earlier seeded draws remain unchanged.

### 2026-11-17 — Ten Primary 1 LPMC25 application sets

- Continued with ป.1, thinnest at 148 maths sets. Readable-text source `mathematics/level/primary-1/11167-LPMC-Math-G1-No25-2567.pdf` has thirty items across twelve exercise pages plus a cover. All thirty are transcribed, independently checked and converted; every printed MC option is retained. No answer key appears in the PDF: records explicitly label answers and option positions as computed. Transcriber and parent reviewed all exercise pages and the small tile/face/dice details. PDF bytes and canonical references are unchanged.
- Added `math.post_interval_distance_p1`, `math.rank_both_ends_p1`, `math.possible_nth_weekday_p1`, `math.equal_pieces_size_rank_p1`, `math.minimum_coins_p1`, `math.latin_missing_sum_p1`, `math.minimum_bags_p1`, `math.distinct_fruit_assignment_p1`, `math.equalize_piles_p1`, `math.digit_inequality_count_p1`. All append to existing unit modules and application stage; no earlier set or shared table is widened. New wording explicitly permits unused coin denominations and a partially filled final bag. Assignment questions use four real fruit categories, with one unique allocation.
- `docs/for_admin/sheet_digestion_primary1_ten.py` claims all thirty items exactly once, adding 27 units and reusing three units. Ten new generators plus existing types cover fourteen questions. Sixteen explicit gaps remain: 2,4,8,11,13,15,18,19,20,23,24,25,26,28,29,30. The paper stays **extracted**, not generated. Private `_notes/primary1-ten/coverage.json` and review/checks preserve this handoff. Knowledge validation: 1,008 units across 479 topic files, zero problems. All 25 mapping scripts rerun byte-for-byte idempotently.
- Source checks distinguish tile6's closed diamond, happy-face label sum13, polyomino option2 rotated180, Latin missing sum16, impossible dice option2, and eight triangles. Q12 gives10 coins if denominations are optional,13 if all must occur; both interpretations are retained. Q13 requires the intended rotation convention. Q19 depends on ordinary sizes, Q24 on an inferred finite-example rule and Q26 on classroom whole-year timing. These caveats are separate from coverage/publication quality.
- All 20 focused checks passed, including 300-seed catalog checks and independent checks of every displayed alternative using exhaustive starts/allocations, rational areas, breadth-first coin states, Latin completion, integral transport and inverse inequalities. Cases cover post1, both size-order directions, seven allowed denomination sets, all blank counts, full/partial bags, every person/fruit answer and all four strict/inclusive signs including zero. All 897 earlier maths knowledge units preserve metadata, claims and coverage references; all 5,149 earlier golden records, seeds and retirements are identical. All 8,685 bank entries remain; only this paper gains item/stage fields.
- ป.1 increases 148→158. Next thinnest: ป.6 (150), then ม.3 (151). Across this continuation: 213 new generators; 44 fully covered papers plus this partial paper; 980 converted digest items. Full catalog: 5,159 sets.
- Validation: 20 focused checks passed. Integration: 22,768 passed, 9 skipped, 33 pre-existing font warnings in 211.68 s. Ruff and whitespace checks pass. All earlier seeded draws remain unchanged.

### 2026-11-18 — Ten Primary 6 fraction, decimal and volume-model sets

- Continued with ป.6, thinnest at 150 maths sets, using readable-text papers `mathematics/level/primary-6/4898-6-2565-1-2.pdf` and `mathematics/level/primary-6/4901-6-2565-1-2.pdf`. All forty questions and 160 MC alternatives are transcribed and independently checked. Transcribers and parent reviewed all eleven pages, including mixed numbers, tiny fraction operands, patterns, nets and both image keys. No PDF bytes, canonical paths or earlier references changed.
- Added `math.mixed_remaining_model_p6`, `math.two_fraction_purchases_model_p6`, `math.fraction_order_statement_p6`, `math.decimal_operation_model_p6`, `math.decimal_division_story_p6`, `math.ribbon_sale_model_p6`, `math.decimal_bag_count_p6`, `math.multiple_cube_volume_p6`, `math.cuboid_capacity_extreme_p6`, `math.square_grid_perimeter_p6`. All append to existing unit modules and application stage. Existing comparisons, simple fraction stories, GCD/LCM, attribute/solid/net recognition and several volume models are reused. Earlier generators/tables remain unchanged.
- Source caveats remain explicit: 4898 Q4 has two true signs; Q11 has no correct operand model (10 1/8 becomes 10 1/2 in keyed B; correct shortfall 10kg); Q15 has no matching expression (10 pieces at 10.50 gives 105, keyed A gives 84.525); Q16 leaves whole/partial bag semantics unstated. New tasks define the price unit, full/partial bags and exact quantities. In 4901 Q1 common-piece GCD wording is incomplete, Q3 assumes common alarm phase, Q5 key varies only size despite shape-and-size wording, and Q11 concatenates two names. Nets are checked as schematic fan/strip layouts with connectivity and face types, without claiming inventory alone guarantees any net. Private records: `_notes/primary6-ten/`.
- `docs/for_admin/sheet_digestion_primary6_ten.py` claims all forty items exactly once, adding thirteen units. Knowledge validation: 1,021 units in 481 topic files, zero problems. All 26 mapping scripts rerun byte-for-byte idempotently. All 924 earlier maths units and topic headers preserve metadata, prior sources and coverage references. Both selected papers reach generated, meaning procedure coverage separately from green publication quality. The Primary 1 LPMC25 paper keeps its extracted stage and sixteen gaps.
- All 20 focused checks pass, including 300-seed catalog checks and independent visible-choice checks using rational conservation, weighted fractional prices, cross-products, inverse pricing units, feasible capacity bounds, enumerated cubes and exposed grid edges. All story/order/revenue/bag/extreme modes are exercised, including twelve bag-capacity/mode combinations and eight row-name/extreme combinations. Revenue alternatives use explicit equal-length symbols; story alternatives pass length-cue checks. All 5,159 earlier golden records, seeds and retirements remain identical. All 8,685 bank records remain; exactly two gain item/stage fields.
- ป.6 increases 150→160. Next thinnest: ม.3 (151), then ป.3 (154). Across this continuation: 223 new generators, 46 fully covered papers plus one partial paper, 1,020 converted digest items. Full catalog: 5,169 sets.
- Validation: all 20 focused checks passed. Integration: 22,757 passed, 9 skipped, 33 pre-existing font warnings in 229.43 s. Ruff and whitespace checks pass. All earlier seeded draws remain unchanged.

### 2026-11-18 — Eleven Secondary 3 system and solid applications

- Continued with ม.3, thinnest at 151 maths sets. Readable-text source `mathematics/level/secondary-3/5198-3-2565-2.pdf` contains forty questions and 160 MC alternatives across nine pages. All are transcribed, converted, independently checked and mapped. Transcriber and parent reviewed every page, including the circle labels, all figures and printed key. PDF bytes and canonical references are unchanged.
- Added `math.system_parameter_difference_m3`, `math.mixture_mass_ratio_m3`, `math.joint_worker_time_m3`, `math.reversed_digit_system_m3`, `math.pyramid_roof_tile_count_m3`, `math.sphere_area_from_volume_m3`, `math.hemisphere_on_cone_area_m3`, `math.sphere_volume_from_circumference_m3`, `math.pyramid_cast_mass_m3`, `math.cone_cup_count_m3`, `math.pyramid_surface_from_height_m3`. All append to existing unit modules and application stage. Existing systems, circle theory/angle chains, basic solid formulas, fraction/unit conversion and volume conservation generators cover the remaining procedures. No earlier set/table is widened.
- Source exceptions remain explicit: Q14 exact child time is 11.25 days with no exact option (printed C12 requires an unstated whole-day convention); Q19 centre/intersection answers overlap and distinct bisectors are required; Q30 area-based answer is 30 tiles (D), contradicting printed A10, and side10/slant6 is impossible for a right regular pentagonal pyramid; Q33 lacks a direct volume option and its printed555.37 comes from prematurely rounding radius5.1, while a great-circle assumption is unstated. New tasks specify feasible dimensions, area-only material estimation, exact work times, great circles, π, full/partial containers and final-only rounding. All physical/rounding assumptions and all corrected diagram values are retained in `_notes/secondary3-eleven/`.
- `docs/for_admin/sheet_digestion_secondary3_eleven.py` claims all forty items exactly once, adding nineteen units. Knowledge validation: 1,040 units across 481 topic files, zero problems. All 27 mapping scripts rerun byte-for-byte idempotently. All 937 earlier maths units and topic headers preserve metadata, prior sources and coverage references. The paper reaches generated for procedure coverage, separate from green publication review. The earlier Primary 1 LPMC25 partial paper retains its sixteen gaps.
- All 22 focused checks pass, including 300-seed catalog checks and independent visible-choice checks using symbolic systems/rates, mass/value conservation, exhaustive digit pairs, integer coverage bounds, admissible pyramid geometry, exact cube roots, sphere/pyramid integration and 3D triangular face cross-products. Both directions, worker cases, all polygon/tiling cases and cup-fill rules are covered. All 5,169 prior golden records, seeds and retirements remain identical. All 8,685 bank entries remain; only this paper gains item/stage fields.
- ม.3 increases 151→162. Next thinnest: ป.3 (154), then ป.5 (156). Across this continuation: 234 new generators, 47 fully covered papers plus one partial paper, 1,060 converted digest items. Full catalog: 5,180 sets.
- Validation: all 22 focused checks passed. Integration: 22,800 passed, 9 skipped, 33 pre-existing font warnings in 217.60 s. Ruff and whitespace checks pass. All earlier seeded draws remain unchanged.

### 2026-12-02 — TPhO 2566 contact-mechanics first wave

- Continued the existing physics sequence with TPhO 22 (2566). Private LFS fetch lacked GitHub credentials; the public question and official-solution mirrors linked by Tonsonphysics matched both bank SHA-256 objects exactly. Reviewed rendered question pp. 1–3 and solution pp. 1–4, including the contact-radius, flattened-wheel and force-distribution figures.
- Theory problem 1 a–i now has nine solvers with three variants each, independent checks, nine registered generators (`phys.tpho2566_q01`–`q09`), named misconceptions, supplemental olympiad curriculum/stage filing and nine knowledge claims. Original answers are symbolic; numerical constants are authored adaptations. The generator for 1h asks the front normal force. All required figure conditions are stated in text; source artwork is not shipped.
- The collision-time question explicitly uses the supplied integral 1.47 (full duration 2.94 hmax/u); numerical quadrature gives 2.943275184 hmax/u. The rolling-radius question explicitly requests first-order approximation and five significant figures so its close choices remain distinguishable. Independent visible-stem checks rederive answers for 100 seeds per generator; symbolic pressure/work integrals and solver variants are also checked.
- `sheetpipe verify`: 9/9 solvers green, 27 variant runs, no missing independent checks. Knowledge validation: 2,008 units in 1,098 topic files, zero problems. Wave integration: 30,142 passed, 5 skipped; the sole failure was the prior frozen sheet inventory, updated together with the catalog count and confirmed by all three characterization checks passing. Ruff and whitespace checks pass. All 5,974 earlier golden records remain unchanged; catalog now 5,983.
- Paper remains explicitly PARTIAL at converted stage: theory problems 2–3 and the experimental paper remain. Next: Faraday-effect theory problem 2, question pp. 4–10. Full-suite completion gate is deferred until the entire paper is digested. Private review/digest records are under `_notes/tpho2566-wave1/` and `_digest/physics/level/upper-secondary/posn-physics/tpho-66-physics/`. Source downloads/renders used temporary storage; canonical bank PDFs remain LFS pointers. Existing uncommitted mathematics/transcript work is preserved separately.

### 2026-12-02 — TPhO 2566 Faraday-effect wave

- Reviewed question pp. 4–10 and official solution pp. 5–9, including the slab, field directions, solenoid and BK7 anomaly graph. Both public source mirrors again matched the bank LFS SHA-256 objects exactly. Parts 2 a–k now have twelve numerical generators (`phys.tpho2566_q10`–`q21`); part h is split into signed rotation and carrier wave number. Theory problems 1–2 total 21 solvers/generators with 63 variants. Theory problem 3 (Quantum Capacitance) and the experimental paper remain pending, so the entry stays explicitly PARTIAL at converted stage.
- The generated questions state wave definitions and positive rotation (+x toward +y). The signed cyclotron parameter is Ωc=-eB/m. Circular-field parts ask the signed y component at varied times; source quarter-period directions are pinned. The acceleration generator asks ax and checks the vector Lorentz force independently. Varied charge-to-mass ratios explicitly belong to an idealized carrier with effective mass. Refractive-index questions retain distinct circular-mode denominators; Jones-vector, oscillator-matrix and carrier-node checks cross-check the formulas.
- BK7 gamma at 510 nm reads approximately 0.788; generators supply gamma explicitly, including authored gamma/wavelength pairs. Direct evaluation with their stated parameters gives V=7.4275789021 rad/(m T), compared with the printed approximately 7.41. This rounding discrepancy is preserved in public sheet metadata and private review notes. The source part k calculation with supplied V=7.415 gives approximately 0.212424 degrees. No source artwork or copied full question text ships.
- Added eleven knowledge units through idempotent `sheet_digestion_tpho2566_faraday.py`. Knowledge validation: 2,019 units in 1,099 topic files, zero problems. All twelve additions have named distractors, hints, supplemental olympiad curriculum/stage filing and golden records. Catalog: 5,995 sets; all 5,983 earlier golden records remain unchanged.
- Validation: 47 focused solver, symbolic, source-direction and 100-seed visible-stem checks passed; all 21 per-set checks passed. Combined integration passed 30,298 checks, 5 skipped, with the existing font/PDF-library warnings. Ruff and whitespace checks pass. Final wording and guide checks passed 6,030 golden/layout/visible-stem tests; the three sets with clarified carrier wording also passed their per-set checks. Completed-sheet full suite remains deferred until all theory and experimental parts are digested.
- Private records: `_notes/tpho2566-wave2/` and the existing theory digest. Temporary source downloads and renders are removed; canonical PDFs remain LFS pointers. Next: Quantum Capacitance, question pp. 11–14. Existing uncommitted mathematics/transcript work is preserved separately.

### 2026-12-02 — TPhO 2566 Quantum Capacitance wave

- Reviewed question pp. 11–14 and official solution pp. 10–13, including the grounded lower plate, negative upper plate, separation and box boundary conditions. Both source mirrors again matched bank SHA-256 objects exactly. All parts 3 a–l now have thirteen generators (`phys.tpho2566_q22`–`q34`): j splits n0 and n(V), and l compares the metal/graphene densities. All three theory problems total 34 solvers/generators and 102 numerical variants. The whole paper remains explicitly PARTIAL because the experimental paper is pending.
- Box solvers cover both spin states and even/odd particle counts, with enumeration and a wavefunction Rayleigh quotient as independent checks. The thermal question asks the equality threshold acrit and explicitly requires a<acrit for resolution; the strict condition has no attained maximum. Grounded source-metal energy is zero; generated reference-potential questions explicitly use E=-eφ with fixed zero reference kinetic energy. Graphene density uses the rationalized positive quadratic root to avoid cancellation and checks the original energy equation by bisection. Quantum capacitance is checked with an independent numerical derivative.
- Source regressions reproduce CG≈1.15e-4 F/m², acrit≈6.60 nm at 300 K, nmetal≈7.18e12 and ngraphene≈5.02e12 m⁻². The paper rounds h and hbar separately, so each equation uses its stated constant. Numerical-edge checks retain a positive stable density at V=1e-12 V and zero density at V=0. No source artwork or full copied question text ships.
- Added eleven knowledge units and reused the existing parallel-plate dielectric unit for CG through the idempotent `sheet_digestion_tpho2566_quantum.py`. Earlier claims and metadata are preserved. Knowledge validation: 2,030 units in 1,100 topic files, zero problems. Catalog now 6,008 sets; all 5,995 earlier golden records remain unchanged.
- Validation: 30 focused source/solver/symbolic/100-seed visible-stem checks and all 34 per-set checks passed. Combined integration passed 30,467 checks, 5 skipped, with existing font/PDF-library warnings. Final explicit CG wording and mapping-format cleanup passed 6,042 golden/visible-stem checks, plus the affected per-set check. Ruff and whitespace checks pass. Whole-paper full suite remains pending until the experimental questions are solved, generated and claimed.
- Private records: `_notes/tpho2566-wave3/` and the existing theory digest. Temporary PDF downloads and rendered pages are removed; canonical bank PDFs remain LFS pointers. Next: the TPhO 2566 experimental paper. Existing uncommitted mathematics/transcript work is preserved separately.

### 2026-12-02 — Complete TPhO 2566 with the slinky/coupled-pendulum laboratory

- Reviewed all 9 question and 11 solution pages; both public mirrors match the bank LFS SHA-256 objects. Fourteen laboratory generators (`phys.tpho2566_q35`–`q48`) cover coil scaling, static self-weight fits, uncertainty, normal and beat timing, folded-coil experimental design, measured effective mass and the ideal continuous-spring model. The entire paper now has 48 independently checked solvers/generators, 144 variants and 48/48 source claims. Both question entries are green; the official solutions are supporting ignored entries. **31/33 physics manifest papers complete.**
- All laboratory stems explicitly identify hypothetical data; practical assembly/measurement is reviewed as protocol and is not claimed to have been performed. Source hand-line values are distinguished from explicit OLS: static intercept 1.5293 mm versus the text's 1.55±0.15; pendulum g=10.7267 and c=17.7227 versus hand-line 10.7 and 17.7. Beat data give mean c=19.801. Source vertical-spring observations match the printed beta values. The ideal continuum relation rx tan x=1 and beta=1/x²-r is derived separately and checked by a finite-element eigenproblem; it is not substituted for the measured beta curve.
- Added nine knowledge units and reused the earlier effective-spring-mass unit. The mapping script is byte-idempotent and preserves earlier metadata/claims. Knowledge validation: 2,039 units in 1,101 topic files, zero problems. Catalog: 6,022 sets; all 6,008 earlier golden records remain unchanged. No source artwork or full copied text ships.
- Validation: all 30 focused laboratory tests pass; all 48 solvers pass with independent checks and 144 variants. The completed-paper full run had 49,567 passes, 14 skips, one private-digest schema failure and two sandbox localhost setup errors. Added canonical hash/stem/pages fields to both private digests; bank/lab rerun passed 53 tests. The PDF-server tests passed all 27 checks with localhost binding permission. All reported issues are resolved without generator/runtime changes after the full run. The final bank/knowledge state also passed 36 consistency checks. Ruff and whitespace checks pass.
- Private records: `_notes/tpho2566-wave4/` and theory/experiment digests under the existing folder. Source downloads and page renders are removed; canonical bank PDFs remain LFS pointers. Existing uncommitted mathematics/transcript work is preserved separately. Next: TPhO 2567.

### 2026-12-02 — TPhO 2567 first piston wave

- Started TPhO 23 (2567) with theory problem 1 a–j. Question PDF (10 pages) and official solution (15 pages) downloaded from public mirrors match bank LFS SHA-256 objects exactly. Reviewed rendered question pp. 1–3 and solution pp. 1–5, including horizontal/vertical piston geometry and the molecular collision diagram. All numerical constants are authored examples for symbolic source answers.
- Added eleven solvers/generators (`phys.tpho2567_q01`–`q11`), splitting f into reflected speed and impulse. Each has three real variants and an independent derivative, quadrature, force balance, finite-mass collision, RK4 or effective-potential check. The source's leftward reflected-speed interpretation additionally requires u>2v in the heavy-wall limit; generated questions state this alongside M≫m. Isothermal stiffness is distinguished from adiabatic stiffness. Dynamic work explicitly keeps only first order in sqrt(Mgas/M), with small corrections. The exponential envelope is not presented as an exact sinusoid at the undamped frequency.
- Added seven knowledge units and reused the existing one-dimensional elastic-collision unit for both f outputs. Mapping is byte-idempotent and preserves earlier claims/metadata. Canonical private digest fields include source hash, stems, page lists and concise source-part references. All 11 reviewed items are claimed. Knowledge validation: 2,046 units in 1,102 topic files, zero problems. Catalog: 6,033 sets; all 6,022 earlier golden records remain unchanged.
- Validation: 25 focused independent-solver, source-relation, approximation-domain, symbolic-integral and 100-seed visible-stem checks passed; all 11 per-set checks passed. `sheetpipe verify`: 11/11 solvers green, 33 variant runs, no missing independent checks. Combined wave integration passed 30,669 checks, 6 skipped, with 53 existing PDF/font warnings. Ruff and whitespace checks pass. Whole-paper full suite remains deferred until all remaining theory and experimental parts are digested.
- The paper remains explicitly PARTIAL at converted stage; only theory problem 1 is claimed/reviewed in public sheet metadata. No source artwork or copied full question text ships. Private review: `_notes/tpho2567-wave1/`; digest under the paper's existing bank folder. Temporary downloads/renders are removed and canonical PDFs remain LFS pointers. Existing uncommitted mathematics/transcript work is preserved separately. Next: theory problem 2 (Z-pinch), question p. 4 onward, then theory problem 3 and the experimental paper. Manifest completion remains 31/33.

### 2026-12-02 — TPhO 2567 Z-pinch wave

- Reviewed theory problem 2 a–g, question pp. 4–6 and official solution pp. 6–11, including the enclosed-current loop, local cell and pressure-balance figures. Both mirrors match bank LFS SHA-256 objects. Nine generators (`phys.tpho2567_q12`–`q20`) cover all seven parts: c splits C=beta I²/a⁴ and the signed gradient; g splits thermal pressure and current. Theory problems 1–2 now have 20 independently checked solvers/generators, 60 variants and 20/20 source claims. The paper remains explicitly PARTIAL at converted stage.
- Checks use enclosed-current quadrature, inward vector J×B, local force balance, pressure differentiation/integration, cylindrical volume weighting, Coulomb-force work integration, finite-slice electron/ion counts and numerical pressure-balance roots. Boundary regressions retain B(0)=0, p(a)=0, mean pressure=p(0)/2, and radius-independent balance current at fixed electron line density and T. The source classical 3kT barrier criterion is explicit and is not described as a universal fusion threshold. Values reproduce the source's approximately 5.56e7 K and 5.5e5 A; rounded temperature input explains the slight intermediate-pressure rounding difference.
- Added eight knowledge units through a byte-idempotent mapping script; no earlier claims or generators are widened. Knowledge validation: 2,054 units in 1,103 topic files, zero problems. Catalog: 6,042 sets, with all 6,033 earlier golden records unchanged. New Z-pinch draws use local half-up three-significant-figure formatting after removing floating-point noise beyond twelve significant figures; the exact 562.5 T tie and negative counterpart are regression-tested. Earlier piston formatting/draws are preserved.
- Validation: 47 focused tests across both waves passed (22 Z-pinch checks, including 100-seed visible-stem checks for each addition); all 20 per-set checks passed. `sheetpipe verify`: 20/20 solvers green, 60 variant runs, no missing independent checks. Combined wave integration passed 30,773 checks, 6 skipped, with 53 existing PDF/font warnings. Ruff and whitespace checks pass. The completed-paper full suite is deferred until the remaining theory and experimental parts are solved, generated and claimed.
- No source artwork or copied full question text ships. Private review: `_notes/tpho2567-wave2/`; the canonical theory digest retains its source hash/stems/page fields. Temporary downloads and renders are removed; canonical PDFs remain LFS pointers. Existing uncommitted mathematics/transcript work is preserved separately. Next: theory problem 3 (properties of matter), question pp. 7–10, then the experimental paper. Manifest completion remains 31/33.

### 2026-12-02 — Physics progress and documentation reconciliation

- Added a current-status table above the historical physics wave records and corrected the obsolete branch/worktree reference. Completion remains 31/33 manifest papers; TPhO 2567 remains partial at 20 generators, 60 variants and 20/20 reviewed-item claims. Next is theory problem 3, then the experimental paper; TPhO 2569 is pending.
- Reconciled the private bank README with these records and linked the latest source reviews. Generated set guides already list 48 TPhO 2566 and 20 TPhO 2567 generators, so they need no regeneration. This update changes documentation only; prior wave validation remains the evidence for the generators.
- Publication scope: the existing physics commits and these documentation updates on the current main and bank branches. Unfinished mathematics/transcript changes remain uncommitted.

### 2026-12-09 — TPhO 2567 properties-of-matter wave (theory problem 3)

- Reviewed theory problem 3 a–l, question pp. 7–10 and official solution pp. 12–15, including the simple-cubic hard-sphere crystal figure (one molecule per cube of side 2R, as the solution uses) and the f≈1.5A^(1/5) exponent, which the text layer garbles. Thirteen generators (`phys.tpho2567_q21`–`q33`): c splits r_min for a given η and the η that gives r_min=k·a₀ (source k=1 → 2π); i and j are separate (β given, and L given). The theory paper is now complete: 33 solvers/generators, 99 variants, 33/33 items claimed. The paper stays PARTIAL at converted stage until the experimental paper is digested.
- Every printed answer was re-derived (SymPy plus numbers): η=2π, Ry=mₑe⁴/(8ε₀²h²), Pₛ=h²/(16π³mₑr⁵)=2.35×10¹² Pa at 0.529 Å, ρ=0.418·A^(2/5) g/cm³, β=0.00717, H_E=15.9 km, the H/a₀ formula, and H_M/H_E=2.11. From the supplied constants a₀ is 0.531 Å and Ry is 13.53 eV; stems that use the printed 0.529 Å or 13.6 eV say so. Part j reduces to H=L/g (β and the molecule mass cancel); this is the q31 cross-check. Part d is generalised to hydrogen-like ions (+Ze, Z=2–5), and Z=1 is regression-tested.
- Independent checks: de Broglie speed route, Coulomb-work quadrature, golden-section minimisation of E(r), bisection on η, a finite difference in V for the pressure, the π/6 packing-fraction route for density, unit-chain β, lift-energy bisection, and building the planet (M, ρ, R, g) for k and l. Stems are re-derived from their printed numbers over 100 seeds per set.
- Nine knowledge units in the new `otk/knowledge/physics/matter-from-fundamental-constants.json` (topic สมบัติของสสารจากค่าคงตัวมูลฐาน), written by the byte-idempotent `docs/for_admin/sheet_digestion_tpho2567_matter.py`. Knowledge validation: 2,290 units in 1,119 topic files, zero problems. Catalog: 6,106 sets, and every earlier golden record is unchanged.
- Validation: `sheetpipe verify` gives 33/33 solvers green, 99 variant runs, no missing independent checks. 28 wave tests and 13/13 per-set checks pass, plus the combined registry batch (provenance, safety, golden draws, science curriculum/stage, layout, characterization, Z-pinch: 15,481 passed) and `test_sheetpipe*` (9,413 passed, 17 skipped). Ruff and whitespace checks pass. The MCQ cue audit is clear for all 13 keys, after q31's ÷1000 slip (same digits as the answer) was replaced with the ×13.6 β slip.
- No source artwork or copied question text ships. Private review: `_notes/tpho2567-wave3/`. Canonical PDFs go back to LFS pointers after the wave. Next: the TPhO 2567 experimental paper, then the completed-paper full suite. Manifest completion remains 31/33.

### 2026-12-09 — Complete TPhO 2567 with the rolling-friction laboratory

- Reviewed the experimental paper (7 pp.) and its solution/marking scheme (14 pp.): a steel ball on parallel rails (ε₁), a rubber ball with rolling friction (ε₂ and d/R with error bars), and the unstable equilibrium on non-parallel rails (C). Eleven generators (`phys.tpho2567_q34`–`q44`) use explicitly synthetic readings. Each solver's PARAMS are the official table, so the source values are regression-tested. Design-only tasks (how to change the angle, the table layout, drawing error boxes) have no single numerical answer; their computational cores are generated instead.
- Unweighted least squares with intercept on the official tables gives slopes of 4.48, 3.59 and 0.849 cm, against the hand-drawn 4.51, 3.646 and 0.833. So ε₁=1.18 (1.17), ε₂=1.72 (1.68), d/R=0.0094 (0.0097) and C=0.679 (0.666); stems name the fit. The printed Δt̄=0.032 s, Δa=0.0013 m/s² and k=1.90 are reproduced exactly. The theory note's ε₁ is (2/5)k²=1.11 (its expression shows k, its value is k²). C=1/√2 was derived independently from the peak of the centre height with β=2θ.
- Checks: bisection for a, numpy lstsq/polyfit, the energy route about the contact line for ε, numpy sample std, finite-difference error propagation, bisection for the line's root and k=1/cos of the contact half-angle, the law of cosines for β, and bisection on dz/dℓ for x_cm. A noise-free synthetic table recovers its hidden ε₂ and d/R. Stems are re-derived from their printed numbers over 100 seeds per set.
- Seven knowledge units in the new `otk/knowledge/physics/rolling-friction-twin-rails.json`, written by the byte-idempotent `docs/for_admin/sheet_digestion_tpho2567_rolling.py`, claim all 11 items against the experiment PDF. Knowledge validation: 2,297 units in 1,120 topic files, zero problems. The paper is complete: 44 generators (33 theory, 11 laboratory), 132 variants, 44/44 claimed, `sheetpipe verify` 44/44 green. Both question entries are `green`; the two solution PDFs are indexed as `ignored` supporting material. Catalog: 6,117 sets, and every earlier golden record is unchanged.
- Validation: the targeted lab batch passed (11/11 per-set; 21,724 registry/paper tests). Completed-paper full suite: 65,433 passed, 17 skipped, 1 failed. The failure was the new private experiment digest missing `sha256`; after the fix `test_sheetpipe_bank.py` passes (23), and the bank, characterization and sheet-pipeline rerun gives 9,416 passed. Ruff and whitespace checks pass. The cue audit is clear for all 11 keys after q34's ×100 slip was replaced with a=s/(2t²).
- `sheetpipe knowledge coverage --mark` also promoted the unrelated `posn1-62-chemistry.pdf`; that change was reverted to keep this contribution to one paper, and it is worth a separate look. Private review: `_notes/tpho2567-wave4/`. Manifest completion: 32/33; next is TPhO 2569.

### 2026-12-09 — Complete POSN 2562 chemistry (written questions 67–75)

- Added nine solvers/generators, `chem.posn2562_q67`–`q75`, for the remaining written questions; the paper has no answer key. Answers: 5.42×10²⁴ C–Cl bonds (9.00 mol), NO⁺/NO₂⁺ with ClOₓ⁻, 168 L, M=mRT/(PV), 14.3%, 58.0 g, 22.0%, 0.250 mol/dm³, C₈H₁₂N₂O₄. Q67's printed equation (CH₄+Cl₂→CHCl₃+H₂) is unbalanced; only the carbon balance is used. Q68 is open-ended and recast as a choice. Q70's symbolic answer uses authored numbers. Q73's equations (73.1) are in the hint, and its percentage (73.2) is generated.
- Checks: bond-list counting, an N-atom balance, PV=nRT for moles first, bisection on the X₂Z percentage, the process run forward with bisection, a nitrate mass-gain route, an ion inventory, and the best-fitting multiple by predicted boiling point. SymPy confirms Z=3X → 1/7 and M=200. `test_posn2562_chemistry_written.py` re-derives each answer from the numbers printed in the stem.
- Nine knowledge files (`otk/knowledge/chemistry/posn2562-q67…q75-knowledge.json`), one per question as in earlier waves. Coverage: 75/75 claimed; `sheetpipe verify`: 75/75 green, 225 variant runs. The bank entry is `green`, and its note says COMPLETE 75/75. Catalog: 6,126 sets (stacked on TPhO 2567), with every earlier golden record unchanged.
- Cue audit: the six numeric sets first showed a rank cue, because their three authored slips always sat on one side. They now set `invent_numbers` so the balancer adds near values on the short side. Q68 first showed a convergent cue; its options were laid out so each wrong one fails differently. All nine are clear.
- Validation: 9/9 per-set checks, 20 own tests, and the registry batch (21,620 passed). Full suite: 65,268 passed, 17 skipped, 0 failed. Ruff and whitespace checks pass.
- `fix/coverage-mark-partial` keeps any note starting "PARTIAL" ("PARTIAL n/m:" with n<m, or "PARTIAL PAPER:") at `converted` when stages are marked, so a partly digested paper is no longer promoted by another sheet's wave. Private review: `_notes/posn2562-chemistry-written/`.

### 2026-12-09 — TPhO 2569 heat-engine wave (theory problem 1)

- Reviewed theory problem 1 a–h (question pp. 1–3, official solution pp. 1–4): a Carnot engine whose piston moves at a finite mean speed, then an endoreversible engine limited by heat conduction. Every printed answer was re-derived: η=1−T_C/T_H; Q_H=RT_H ln(V_b/V_a); W=R(T_H−T_C)ln α; τ=2(V_c−V_a)/(Av̄); f=(1−1/β)ln α/(2(β^{3/2}α−1)); β*=5/3, η*=2/5; g=η′(η−η′)/(4(1−η′)); η′*=1−√(1−η).
- Eight generators, `phys.tpho2569_q01`–`q08` (`otk/sets/physics/olympiad/tpho2569.py`). Symbolic answers are generated with authored numbers. Part a (a proof) applies the entropy balance numerically. Part f generalises γ: for α≫1 the same maximisation gives β*=γ, so draws vary γ rather than always asking for 2/5. The sketches of P(β) and P(η′) are not generated.
- Independent checks: bisection on the entropy balance, Simpson quadrature of p dV over all four legs, the four piston strokes summed through V_d=V_aV_c/V_b, a whole cycle in SI units for P, golden-section maximisation, and bisection on the conduction balance for T_H′. SymPy confirms e, β*=γ, g and η′* in `otk/tests/test_tpho2569_engine.py`, which also re-derives every drawn answer from its stem.
- Knowledge: four units in the new `otk/knowledge/physics/finite-time-heat-engines.json`, written by the idempotent `docs/for_admin/sheet_digestion_tpho2569_engine.py`. `sheetpipe verify`: 8/8 green, 24 variant runs. Coverage 8/8. The bank entry is `converted` with a "PARTIAL PAPER:" note, and `knowledge coverage --mark` left it there.
- Cue audit clear for all eight. Validation: 8/8 per-set checks, 18 wave tests, and the registry/sheetpipe batch (31,277 passed). Ruff and whitespace checks pass. Catalog: 6,134 sets.
- Private review: `_notes/tpho2569-wave1/`. Next: theory problem 2 (graphene hydrodynamics), question pp. 4–7.

### 2026-12-09 — TPhO 2569 graphene wave (theory problem 2)

- Reviewed theory problem 2 a–i (question pp. 4–7, official solution pp. 5–8): Ohmic and viscous (hydrodynamic) electron flow in an infinitely long graphene channel, then Joule heating with the edges held at T₀. All printed answers re-derived: j=ne²Eτ/m (uniform, against E); I=ne²Eτw/m; j(y)=ne²E(w²/4−y²)/(2νm) (parabolic); I/w=ne²Ew²/(12νm); ΔT̄=ne²E²τw²/(12ηm) and ne²E²w⁴/(120νηm).
- Part g: the graph's σ axis is in (kΩ)⁻¹=10⁻³ S. The slope 1.9/0.25=7.6 (kΩ)⁻¹/μm² gives ν=0.309 m²/s against the printed ≈0.3. Reading kΩ⁻¹ as 1000 S (off by 10⁶) is a named slip.
- Nine generators, `phys.tpho2569_q09`–`q17`. Parts b and e (pick the momentum-density picture) are text choices among described profiles. Each distractor is a named mistake: the wrong sign of the charge, the viscous shape in Ohmic flow, or the peak at the edges.
- Independent checks: the Drude equation relaxed to steady state, Simpson integration of the profiles, finite-difference (Thomas) solutions of the viscous and heat equations, bisection on ν against an integrated σ, and classification of the grid profile for b/e. SymPy `dsolve` re-derives d, f, h and i in `otk/tests/test_tpho2569_graphene.py`, which also re-derives each numeric draw from its stem.
- Cue audit: q11 (power-of-ten slips kept the answer's digits) and q13 (the answer's text sat in the middle of the others) were convergent; their distractors were replaced, and all nine are clear. `test_variants_actually_move_the_constants` caught b/e variants that repeated the defaults; they now vary a signed field and τ or ν.
- Knowledge: four units in the new `otk/knowledge/physics/graphene-electron-hydrodynamics.json` (`docs/for_admin/sheet_digestion_tpho2569_graphene.py`). `sheetpipe verify`: 17/17 green, 51 variant runs; coverage 17/17; the bank entry stays `converted` (PARTIAL PAPER). Catalog: 6,143 sets. Private review: `_notes/tpho2569-wave2/`. Next: theory problem 3 (boomerang), question pp. 8–11.

### 2026-12-09 — TPhO 2569 boomerang wave (theory problem 3); theory paper complete

- Reviewed theory problem 3 a–j (question pp. 8–11, official solution pp. 9–13): a four-plate cross boomerang. All printed answers re-derived: I=Mℓ²(β²+4)/12; p=1, q=2; v_t=ωr+v cos θ; F=ρC_Lβℓ²(⅔ω²ℓ²+v²) (α=⅔,0,1, independent of θ); τ=⅔ρC_Lβℓ⁴ωv (λ=0,⅔,0); Ω=8ρC_Lβℓ²v/(M(β²+4)cos φ); R=M(β²+4)cos φ/(8ρC_Lβℓ²); a faster throw lowers φ through F sin φ=Mg, so R grows.
- Ten generators, `phys.tpho2569_q18`–`q27`. Adaptations: b also uses power and mass-flow left-hand sides; d asks for the upper/lower tip ratio (v+ωℓ)/(v−ωℓ), because within the model the side wings have v_t→0 near the hub, so "slowest at the lower tip" holds only along the vertical wings; g asks for the lines of L and τ (the sign of τ depends on the figure's axes); j gives R₂/R₁=cos φ₂/cos φ₁ at fixed spin.
- Independent checks: a 2-D Simpson integral of r² dm over the plates, a brute-force search of dimension exponents, velocity vectors projected onto each wing, the four wings' lift and torque vectors integrated strip by strip, Ω=τ/(Iω cos φ) from those integrals, R=v/Ω, and bisection for φ in the vertical balance. SymPy re-derives a, b, e, f, h and i in `otk/tests/test_tpho2569_boomerang.py`, which also re-derives each numeric draw from its stem.
- Cue audit clear for all ten. q18's "thin rod about its end" slip (Mℓ²/3) was within 1% of the answer for β≪1, so it was replaced by the parallel-axis distance slip (ℓ for ℓ/2).
- Knowledge: five units in the new `otk/knowledge/physics/boomerang-dynamics.json` (`docs/for_admin/sheet_digestion_tpho2569_boomerang.py`). `sheetpipe verify`: 27/27 green, 81 variant runs; coverage 27/27. The theory question entry is `green` with a COMPLETE note, and the official solution is `ignored` as supporting material. Catalog: 6,153 sets. Validation: 27/27 per-set checks and the registry/sheetpipe batch (31,529 passed); Ruff and whitespace pass.
- A one-line edit truncated `tpho2569.py` during this wave (it opened the file for writing before reading it). The module was restored from the wave-2 commit and the wave-3 code re-applied; the batch above ran on the restored file.
- Private review: `_notes/tpho2569-wave3/`. Next: the experimental paper.

### 2026-12-09 — TPhO 2569 semiconductor laboratory; TPhO 2569 complete

- Reviewed the experimental paper (9 pp.) against the official solution and marking scheme (23 pp.): parts 0–3, which cover the meter-error rule, a 20-resistor voltage divider, a Zener diode in forward and reverse bias, and an n-channel JFET in the ohmic and saturation regions.
- Ten generators, `phys.tpho2569_q28`–`q37`:
  - meter error ±(a%+k digits);
  - V_iB along the divider;
  - the ideality factor n from ln I against V_d;
  - ΔI from V_R and R_z;
  - the Zener dynamic resistance from the two highest points;
  - R₀ from the ohmic slope;
  - V_P and R₀ from the 1/R_DS line;
  - I_DSS and V_P from the √I_DS line.
- The readings in the draws are synthetic and the stems say so. Fits are unweighted least squares with an intercept.
- On the official tables, least squares gives values that differ from the solution's hand-drawn lines. Each is recorded in its sheet item:
  - n = 1.06 (printed 1.1 ± 0.1);
  - R₀ = 61.7 Ω (printed 60.0);
  - V_P from 1/R_DS = −1.55 V (printed −1.80; the −978 mV point lies off the drawn line);
  - I_DSS = 18.4 mA (printed 18.1);
  - V_P from √I_DS = −1.817 V (printed −1.82).
- Independent checks:
  - closed-form least squares in the solvers against `numpy.polyfit` in other units;
  - a Kirchhoff current sum for the divider;
  - display-count arithmetic for the meter;
  - numeric partial derivatives for ΔI.
  - SymPy re-derives the three linearisations in `otk/tests/test_tpho2569_lab.py`, which also re-derives every draw from its stem.
- Cue audit: q34 and q37 were flagged as convergent because the sign-slip distractor (+V_P) almost matched the answer. That slip was replaced by a half-way reading (V_GS where R_DS doubles, or where √I_DS halves); the audit is now clear for all ten.
- Knowledge: five units in the new `otk/knowledge/physics/semiconductor-device-characteristics.json` (`docs/for_admin/sheet_digestion_tpho2569_lab.py`).
- Results:
  - `sheetpipe verify` is green for 37/37 with 111 variant runs; coverage is 10/10.
  - The experiment question entry is `green`; the official solution is `ignored`.
  - Catalog: 6,163 sets.
  - Targeted batch: 31,578 passed.
- **TPhO 2569 complete; all 33 manifest papers are digested.** Private review: `_notes/tpho2569-lab/`.

### 2026-12-09 — exam-venue mathematics papers to `green` (pilot)

- Goal: take the 143 `extracted` exam-venue mathematics papers (3,708 items) to `green`. As for the national papers, a paper is green once its own package under `otk/sheets/` has one verified solver per question. Items may leave `generator` empty; problem sets for these papers' knowledge units are tracked separately (`sheetpipe plan`).
- Function-valued answers (ODE solutions, inverse transforms, potentials) are recorded as coefficient tuples on a basis that the item's `note` states, and each note quotes the printed answer.
- The `check` routes live in `otk/sheets/_shared/calculus.py`:
  - Gauss–Legendre quadrature, integrating in the other order or coordinate system;
  - RK4 integration followed by a least-squares projection onto the basis;
  - line integrals for exact equations;
  - residues for inverse Laplace transforms.
  `solve` never uses them.
- Pilot: the three Suranaree 103105 Calculus III finals (`sut73100_math`, `sut73101_math`, `sut73106_math`; 17 items).
  - Every printed answer is reproduced, and `verify` passes with 51 variant runs.
  - `bank scan` moved the three records to `green`.
- Suranaree, all fifteen papers (2026-12-09): `sut73092`, `sut73100`, `sut73101`, `sut73103`, `sut73106`, `sut73108`, `sut73110`, `sut73112`, `sut73114` (Calculus III), `sut72892`, `sut72893`, `sut72895`, `sut72901`, `sut72906` (Calculus II) and `sut29993` (Calculus I with numerical methods); 464 items, all `green`.
  - Later papers reuse earlier families by import (`from otk.sheets.sut72895_math.q24 import check, solve` with the item's own PARAMS); per-sheet helpers (`_lines`, `_planes`, `_meet`, `_pf`, `_crit`) are shared the same way.
  - Option items whose options are formulas (antiderivatives, lines, planes) are answered as the tuple of correct options: `solve` compares with the derived form, `check` differentiates or substitutes numerically.
  - Where the key is blank or disagrees, the solver records the derived answer and the item's note says why: e.g. `sut72895` q22 (key gives the line's own direction as perpendicular), `sut72901` q44 (four options are perpendicular), `sut72906` q46 and q50 and `sut72901` q56 (printed point not on the curve or surface), `sut73114` q12/q16 (all options drop the factor on the constant).
  - Exam-venue stages now: 15 green, 9 generated, 128 extracted, 15 ignored. Next: Burapha (39), Suan Sunandha (26), MWIT/KVIS and the rest.
- Burapha, first sixteen of thirty-nine papers (2026-12-09), 368 items:
  - Papers: all eight 302281/30228159 ODE papers (`buu73248`–`buu73255`), five 302114 Calculus for health science papers (`buu73217`–`buu73221`, `buu73223`), the 2565 calculus final (`buu73214`) and Engineering Mathematics 3 midterm 1/2565 (`buu73246`).
  - No Burapha paper prints a key: each item's note says the answer is the transcriber's worked answer, which `solve` re-derives and `check` confirms. Where the transcriber left an item blank or erred, the derived answer is recorded with a note: e.g. `buu73214` q11 (+ 2 cos x, not + cos x), `buu73251` q13 (solved as printed, constant 81), `buu73253` q17 (Fourier transform convention), `buu73252` q15 and `buu73218` q4.
  - New per-sheet helpers, imported by later papers:
    - `buu73255_math`: `_lap` (piecewise transforms by quadrature; fixed-Talbot inversion with delays, delta weights and a shift past right-half-plane poles), `_sing` (regular and irregular singular points), `_series` (power-series recurrences), `_form` (the form of y_p).
    - `buu73248_math._euler`: Cauchy–Euler exponents from samples in ln x.
    - `buu73252_math._class`: ODE/PDE, order, degree and linearity, measured from the residual.
    - `buu73214_math._anti`: antiderivatives by fitting quadrature values.
    - `buu73246_math._conv`: numeric evidence for series tests, and Taylor coefficients by Cauchy integral.
    - `buu73217_math._num`: Richardson-extrapolated derivatives and limits.
  - Graph sketches are recorded as their key features (vertex, intercepts, parabola coefficient, jump), and definitions as their conditions applied to a worked function.
  - Exam-venue stages now: 31 green, 9 generated, 112 extracted, 15 ignored. Next: the remaining 23 Burapha papers (calculus, Engineering Mathematics I–III, 73294/73295), then Suan Sunandha.
- Burapha, twenty-one more papers (2026-12-09), 531 items:
  - Papers: calculus (`buu73210`, `buu73212`, `buu73213`, `buu73216`, `buu73295`), Engineering Mathematics I (`buu73224`, `buu73225`, `buu73227`, `buu73229`–`buu73232`), II (`buu73233`, `buu73234`, `buu73237`, `buu73238`) and III (`buu73239`, `buu73240`, `buu73242`, `buu73243`, `buu73245`).
  - Set aside, not green: `73228` (item 11's graph is a blank grid) and `73294` (items 9–11's graph is a blank grid; checked on the page). The verifier has no way to mark an item unsolvable, so these wait for a decision.
  - Corrections and readings, each noted in its sheet:
    - Transcriber errors corrected: `buu73216` q21, `buu73230` q9 and q17, `buu73237` q4 (arc-length integrand (2x² − 1)), and `buu73240` q12 (the paper prints (x + 3)ⁿ/(2n), so −4 ≤ x < −2).
    - Ambiguous items keep every reading: `buu73237` q6 (trapezoid and midpoint), `buu73238` q16 (M_x and I_x), and `buu73295` q18 (the shading does not print: the areas from x = −1 and from x = 0).
    - Fourier transforms (`buu73239` q6, `buu73242` q6, `buu73245` q6) use Kreyszig's 1/√(2π) convention, which the course cites.
    - Homogeneity of nonlinear PDEs is not recorded where it depends on convention (`buu73242` q17, `buu73245` q21).
    - Items that ask only for bounds or an unevaluated integral record its value.
  - New per-sheet helpers:
    - `buu73239_math`: `_roots` (ODE bases from characteristic roots, recovered numerically from the polynomial) and `_pde` (linear and semilinear PDEs, by affinity tests on random jets of the residual).
    - `buu73242_math._pde` and `buu73245_math._pde` add quasilinear and homogeneity.
    - `buu73237_math._polar`: polar-graph signatures (lobes, tips on an axis, direction of greatest extent).
    - `buu73240_math`: `_verdict` (series verdicts from integral growth) and `_alt` (absolute versus conditional convergence).
    - `buu73230_math._poly`: polynomial monotonicity, extrema and concavity.
    - Integrals with square-root endpoints are checked after a trigonometric substitution so Gauss quadrature stays accurate.
  - Exam-venue stages now: 52 green, 9 generated, 91 extracted, 15 ignored. Next: Suan Sunandha (26), then MWIT/KVIS and the rest.
- Suan Sunandha, all twenty-six papers (2026-12-09), 498 items:
  - Papers: Mathematics 1 and 2 (MAP1402/MAP1403: `ssru72718`, `ssru72719`, `ssru72730`, `ssru72732`), abstract algebra (MAC3310/MAP2403: `ssru72745`–`ssru72753`, `ssru72755`) and mathematical analysis (MAC3309/MAC3310/MAP2406: `ssru72761`, `ssru72762`, `ssru72764`–`ssru72773`).
  - Proof items follow the posnnat precedent: the answer is a verdict or the quantity that drives the proof (a least gap, a Lipschitz constant, a limit, an index), and `check` confirms it by brute force. Group claims are checked over every group table of order ≤ 6 or every subgroup of S3, S4, D4 and A4; ring claims over Z_n and small products; inequalities over exact grids; limits and series by values far out, Richardson extrapolation or block ratios.
  - Where the printed key and the computation disagree, the computed answer is recorded with a note, e.g. `ssru72750` q08 (the key's n = 5 is wrong). Permutation products the paper leaves unoriented (`ssru72753` q05, q18) are read right to left, as the course's printed keys compose.
  - Two opinion essays in `ssru72755` (items 10.1 and 10.2) have no mathematical answer and are left out of its `sheet.json`; the bank digest keeps them. `ssru72771` q07 asks to estimate an integral that the given data do not determine; its substitution's factor and limits are recorded.
  - New per-sheet helpers, imported by later papers: `ssru72745_math._grp` (group tables, permutations, closures), `ssru72746_math._mask` and `_quad` (subrings and ideals of matrix rings, Z[√−d]), `ssru72747_math._units` (Z_n*), `ssru72753_math._perm` (cycle products by tuples and by tracing) and `ssru72761_math._ana` (rational limits by degree and sign analysis, and their numeric readings).
  - Full suite after the batch: 77,195 passed, 95 skipped; Ruff clean.
  - Exam-venue stages now: 78 green, 9 generated, 65 extracted, 15 ignored. Burapha `73228` and `73294` still wait on their blank graphs. Next: MWIT/KVIS and the school pre-tests.
- KVIS and MWIT M.4 entrance papers (2026-12-09), 13 papers, 253 items green:
  - Papers: KVIS `kvis10035`, `kvis8515`, `kvis9694`; MWIT `mwit3891`, `mwit11349`, `mwit8519`, `mwit8352`, `mwit8353`, `mwit8354`, `mwit8355`, `mwit10507`, `mwit10523`, `mwit10526`. Level `สอบเข้า ม.4`.
  - Most are recollections (จากความจำ) or tutor scans of the same few exams. A later copy re-exports the first copy's solvers with its own values (`mwit10507` and `mwit10523` from `mwit8353`, `mwit8519` and `mwit8354`; `mwit10526` from `mwit8352`), so one exam has one solver.
  - Items left out of `sheet.json` (the bank digest keeps them): a recollection that is incomplete, contradicts itself, has no question, or whose derived answer matches none of its printed options, and items whose figure cannot be rebuilt. Each paper's commit lists its left-out items and why. An item the stem leaves open but that has a small set of readings keeps every reading as a tuple instead (e.g. `mwit8519` q14).
  - Full suite after the batch: 78,626 passed, 108 skipped; Ruff clean.
- School papers (2026-12-09): `nud29931` (NUD Prep Test 2019, level `สอบเข้า ม.1`, 28 of 30), `posnbkk4318480` (POSN camp 1 2561, the same exam as `posn2561_math`: it re-exports those solvers and records this copy's other readings of items 3 and 26), `roiet30904` (Roi-Et Pre-Gifted 2568, `สอบเข้า ม.1`, 37 of 40).
  - Exam-venue stages now: 94 green, 9 generated, 49 extracted, 15 ignored. Next: Khon Kaen NETSAT, PSU PMC, PCSHS, Samsen, Satriwithaya, Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- Khon Kaen University NETSAT recollections (2026-12-09), 6 papers, 194 items green, level `สอบเข้ามหาวิทยาลัย`:
  - Papers: `kku23631` (2569, 34/34), `kku30346` (2/2569, 40/40), `kku46` (2569/1, 31/34), `kku30593` (2567, 31/32), `kku52` (Aug 2567, 29/30), `kku74498` (Feb 2567, 29/33).
  - The recollections repeat two exams with other numbers: `kku46` re-exports `kku23631`'s solvers, `kku74498` re-exports `kku30593`'s, each with its own values and variants.
  - Left out under the same policy as the KVIS/MWIT batch (listed in each commit): cube colourings that depend on whether rotations count as the same, cut-off or inconsistent items, an essay proof and an under-determined figure.
  - From this batch on, each paper runs only the targeted test batch; the full suite is left for shared-code changes or a release.
  - Exam-venue stages now: 100 green, 8 generated, 44 extracted, 15 ignored. Next: PSU PMC, PCSHS, Samsen, Satriwithaya, Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- PSU Mathematics Competition (PMC) papers (2026-12-09), 7 papers, 277 of 280 items green:
  - Papers: `psu7869` (2567 ประถมปลาย), `psu7870` (2567 ม.ต้น), `psu7871` (2567 ม.ปลาย), `psu7872` (2568 ประถมปลาย, 39/40), `psu7873` (2568 ม.ต้น), `psu7874` (2568 ม.ปลาย, 38/40) and `psu29943` (2569 ม.ต้น). Levels `แข่งขัน ประถมปลาย`, `แข่งขัน ม.ต้น` and `แข่งขัน ม.ปลาย`.
  - No paper prints a key: every answer is derived by `solve` and confirmed by `check`. Claim items return the true (or false) option numbers, as a tuple when several apply.
  - Left out: `psu7872` q28 (nested squares and circles: the shading as described gives 4π/(π − 2), not the transcript's 8), `psu7874` q8 (statistics claims that turn on wording) and q30 (whether "decreasing on (−9, 7)" may skip x = −1; 3 and 4 are both choices).
  - Recorded against the transcript: `psu7874` q35 counts 14 of 100 pairs, 7/50, not 14/50. `psu7873` q37 also fits m = 80, which is not a choice.
  - Targeted batch per paper only.
  - Exam-venue stages now: 107 green, 6 generated, 39 extracted, 15 ignored. Next: PCSHS, Samsen, Satriwithaya, Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- PCSHS Science-Mathematics Test papers (2026-12-10), 6 papers, 149 of 161 items green:
  - Papers: `pcshs13039` (2559 ม.ต้น, 25/30, level `แข่งขัน ม.ต้น`), `pcshs29920` (2568, 23/25), `pcshs30660` (2559 ป.6, 24/25), `pcshs3220` (2565 ป.6, 26/27), `pcshs3225` (2560 ป.6, 26/29) and `pcshs8441` (2566 ป.6, the Pre-test ชุดที่ 66 pages of the file, 25/25); the primary papers use `แข่งขัน ประถมปลาย`.
  - No paper prints a key (3220 and 8441 carry handwritten tutor answers). Where the tutor and the stem disagree the stem wins: `pcshs3220` q5 is the family's 600 litres, not 120 per person, and q13 is the 210 km run, not the dial reading.
  - Left out (listed in each commit): illegible or degraded stems (`pcshs13039` 1.5, 1.13–1.15, 2.8; `pcshs3225` 2.10), shading not visible in the scan (`pcshs3225` 1.5, 2.8), figures that do not fix the answer (`pcshs29920` 1.8 folding, 1.10 graph read by eye; `pcshs3220` q15 overlapping squares) and a stem with two readings (`pcshs30660` 1.7).
  - Targeted batch per paper only.
  - Exam-venue stages now: 113 green, 6 generated, 33 extracted, 15 ignored. Next: Samsen, Satriwithaya, Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- Samsen Wittayalai ม.1 entrance pre-tests (2026-12-10), 4 papers, 119 of 122 items green, level `สอบเข้า ม.1`:
  - Papers: `samsen31123` (Pre-Test 2568, 33/34), `samsen31202` (Pre-Test 2567, 2 ธ.ค. 66, 34/34), `samsen31203` (Pre-Test 2567, 3 ธ.ค. 66 special programme, 34/34) and `samsen3228` (2558, 18/20).
  - `samsen31203` repeats 31202's questions with new numbers: 27 of its items re-export 31202's solvers with their own values.
  - Left out: `samsen31123` q1 (the computed sum 506 matches no choice), `samsen3228` q17 and q18 (two readings, both printed as choices).
  - Exam-venue stages now: 117 green, 6 generated, 29 extracted, 15 ignored. Next: Satriwithaya, Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- Satri Withaya ม.1 entrance pre-tests (2026-12-10), 6 papers, 132 of 140 items green, level `สอบเข้า ม.1`:
  - Papers: `satri22818` (2568, 20/20, printed key agrees), `satri23486` (2569 special programme, 22/25), `satri23488` (2569, 19/20), `satri23490` (2568 basic knowledge, 24/25), `satri3822` (2559, 28/30) and `satri3823` (2564, 19/20).
  - Left out: figures the transcript describes too loosely to rebuild (`satri23486` q11, q12, q15; `satri23488` q9; `satri23490` q10; `satri3822` q6, q16) and `satri3823` q14 (its printed angle disagrees with its own data).
  - Exam-venue stages now: 123 green, 6 generated, 23 extracted, 15 ignored. Next: Srinakharinwirot Patumwan, Stri-Siriket, Suankularb, Triam Udom.
- Patumwan Demonstration School (Srinakharinwirot) ม.1 entrance papers (2026-12-10), 4 papers, 77 of 79 items green, level `สอบเข้า ม.1`:
  - Papers: `swu23472` (2568 recollection, 20/21), `swu8367` (2560 with a Big Brain practice set, 19/19), `swu8455` (2555, 25/25) and `swu9861` (2569 recollection, 13/14). Every paper carries a teacher's or tutor's handwritten key; all agree with the derived answers.
  - `swu8455` items 1–8 are the Big Brain set bound in 8367 and re-export those solvers.
  - Left out: `swu23472` q9 (the answer is a picture of creases) and `swu9861` q14 (region adjacency of a figure).
  - Exam-venue stages now: 127 green, 6 generated, 19 extracted, 15 ignored. Next: Stri-Siriket, Suankularb, Triam Udom.
- Stri-Siriket Young Mathematicians Competition 2566 (2026-12-10), 5 papers, 212 of 225 items green:
  - Papers: `ssk29646` (ม.3, 44/45), `ssk29647` (ม.2, 41/45), `ssk29648` (ม.1, 41/45) at level `แข่งขัน ม.ต้น`; `ssk29649` (ป.5-6, 41/45) at `แข่งขัน ประถมปลาย`; `ssk29650` (ป.3-4, 45/45) at a new level `แข่งขัน ประถมต้น`.
  - No paper prints a key.
  - Left out: inconsistent or misprinted data (`ssk29647` 1.12, 2.5; `ssk29648` 1.12), a stem-and-leaf where no statement holds as printed (`ssk29647` 1.22), a probability whose choices need an unstated model (`ssk29646` 1.31), two readings both printed (`ssk29649` 1.23), naming a congruence criterion (`ssk29647` 1.27), and figures that cannot be read fully (`ssk29648` 1.15, 1.19, 1.20; `ssk29649` 1.30, 1.31, 1.32).
  - Exam-venue stages now: 132 green, 6 generated, 14 extracted, 15 ignored. Next: Suankularb, Triam Udom.
- Suankularb Wittayalai ม.1 entrance pre-tests (2026-12-10), 8 papers, 192 of 210 items green, level `สอบเข้า ม.1`:
  - Papers: `suan23482` (ครั้งที่ 11 GATE 2568, 24/25), `suan23484` (ครั้งที่ 12 regular 2569, 18/20), `suan31124` (ครั้งที่ 11 regular 2568, 19/20), `suan31126` (ครั้งที่ 8 2565, 28/30), `suan3205` (2562, 23/30), `suan3208` (2560, 29/30), `suan3226` (ครั้งที่ 7 2563, 28/30) and `suan3826` (ครั้งที่ 12 GATE 2569, 23/25).
  - Printed worked answers (3205, 3208) agree with every derived answer except `suan3205` q19, which computes 12.1 baht but marks 1.21; 12.1 is recorded. `suan23482` q16 derives 5 where the transcript recorded 1.
  - Left out: items that only ask to name a solid, property, chart type or likelihood (`suan3205` q9, q24–q26, q28–q30; `suan31126` q16; `suan3226` q22, q26), figures too blurred or dense to fix the answer (`suan31124` q16, `suan31126` q15, `suan3208` q21), impossible data (`suan3826` q8) and two readings both printed (`suan3826` q21), plus the items listed in the `suan23482` and `suan23484` commits.
  - Targeted batch per paper only.
  - Exam-venue stages now: 140 green, 6 generated, 6 extracted, 15 ignored. Next: Triam Udom.
- Triam Udom Suksa ม.4 entrance papers (2026-12-10), 4 papers, 137 of 157 items green, level `สอบเข้า ม.4`:
  - Papers: `tu3848` (2566, 29/30), `tu8548` (MathForTU 2565, 36/37), `tu8550` (MathForTU 2564, 41/44) and `tu3843` (TU89 2569 recollection, 31/46).
  - No paper prints a key. `tu3848`'s choices are placeholders (111–444), so its answers are recorded as values. `tu8550` q15 re-exports `tu8548` q19. `tu3843` q29 records the computed choice 3 where the file highlights 4.
  - The `tu3843` digest had doubled ข้อ 39 (its "1)"/"2)" case lines were read as sub-items); the transcript now reads "กรณีที่ 1:" / "กรณีที่ 2:" (bank commit 7b9d556b).
  - Left out: `tu3843` items with a missing stem, expression or line (q13, q27, q34, q40, q42, q43, q45), a doubtful sign (q23), inconsistent data (q21, q36), an unreadable block count (q30), two choices fitting (q38, q44), an answer in no choice (q41) and a single surviving choice (q46); plus the items listed in the `tu3848`, `tu8548` and `tu8550` commits.
  - Exam-venue stages now: 144 green, 6 generated, 2 extracted (Burapha 73228 and 73294, blocked on blank graphs), 15 ignored.
- Burapha `73228` and `73294`, the two papers set aside for blank graphs (2026-12-10), 48 of 52 items green, level `มหาวิทยาลัย`:
  - Papers: `buu73228` (30212159 Engineering Mathematics I, summer 2560, 25/26) and `buu73294` (30211764 Calculus, 1/2565, 23/26).
  - Landed the way later papers were: the graph items are left out of the sheet rather than waiting for the verifier to mark them unsolvable. Left out: `buu73228` item 4 (4.1–4.4) and `buu73294` items 9.1–9.3, whose curve is missing from the PDF (only the grid prints).
  - Sketch items are recorded by their key features, as in `buu73227`; derivatives as values at three sample points, checked with `buu73217_math._num`.
  - Exam-venue stages now: 146 green, 6 generated, 0 extracted, 15 ignored. Every extracted exam-venue paper is green.
- The six "generated" exam-venue papers (2026-12-10), 151 of 160 items green:
  - Papers: `kvis12354` (MWIT/KVIS exponents compilation, 2/2, level `สอบเข้า ม.4`); the POSN Bangkok camp 1 selection papers `posnbkk11318` (2569, 28/30), `posnbkk23522` (2568, 27/30), `posnbkk23530` (2567, 30/30) and `posnbkk23532` (2566, 28/30), level `โอลิมปิก (สอวน.)`; and `yaso29580` (Yasothon Pittayakom M.3 talent contest 2569, 36/38, level `แข่งขัน ม.ต้น`).
  - None prints a key. Every answer is re-derived by `solve` and confirmed by `check`. Figure items were read from rendered pages (e.g. `posnbkk11318` item 16, `posnbkk23532` items 23 and 25).
  - Left out, each listed in its commit: `posnbkk11318` 5 and 20 (text says EA = 18, the figure 8); `posnbkk23522` 7, 19 and 25; `posnbkk23532` 15 (reads as a count or as the largest member) and 30 (the condition cannot hold as printed); `yaso29580` 1.13 (no real root as printed, but built to give 2) and 1.28 (blank denominators).
  - `yaso29580` item 1.6's derived answer (7) is not among the printed choices.
  - Exam-venue stages now: 152 green, 0 generated, 0 extracted, 15 ignored. Every exam-venue mathematics paper in the bank is green.
- POSN camp 1 selection mathematics 2569 (`posn1-69-math`, 2026-12-10), 29 of 30 items green as `posn2569_math`, level `โอลิมปิก (สอวน.)`:
  - Items 1–7 were read from rendered pages because the text layer scrambles their formulas. Items 16 and 20–24 follow the figure readings in the bank's notes.
  - Two answers correct the bank digest, and the bank's notes are fixed to match. The problem sets already used the corrected values.
    - Item 26: rule 4 means F finishes after D and A but before C, which gives (D,A), (E,B), (E,D), not five pairs.
    - Item 29: the passes simulated as printed leave 1182 switches on, not 845.
  - Left out: item 27. "จำนวนคี่ที่เรียงติดกันจากมากไปน้อย" can mean consecutive odd digits (one suffix, 20861) or any odd digits in descending order (eight suffixes; the digest and `math.descending_password_suffix` use this reading).
  - `posn-math` stages now: 25 green, 1 ignored. Every POSN national mathematics paper in the bank is green.
- Roonpii level papers, Secondary 3 (2026-12-10), the three "generated" Salesian midterms green, 106 of 120 items, level `ม.3`:
  - Papers: `m3_5196_math` (ค23101 term 1 2564, 37/40), `m3_5198_math` (term 2 2565, 34/40), `m3_5202_math` (ค23102 term 2 2567, 35/40). Each has a printed key, so the notes quote it.
  - Each solver records the mathematical answer (an inequality as (op, bound), roots or a point as a tuple, "one"/"none"/"many" for a system), not the option number; which-option items (factoring, equation form, picking a system) record the option. Variants then change the constants freely.
  - `m3_5198` item 14: the printed key (12 days) is wrong; the work rates give 45/4 = 11.25 days.
  - Left out: statement-only circle items (5198: 16, 17, 19, 20; 5202: 16–20); 5196 item 2 (translating a sentence) and 13, 15 (more than one true option); 5198 item 30 (a regular pentagon of side 10 cannot have slant height 6) and 33 (no option matches; data not enough if the circle is not a great circle).
  - Every `secondary-3` paper that was at "generated" is now green. Next: Primary 6 (8 generated, 1 extracted), then Primary 5 down to Primary 1.
- Roonpii level papers, Primary 6 (2026-12-10), eight Salesian papers green (seven "generated", one "extracted"), 123 of 162 items, level `ป.6`:
  - Papers: `p6_4867_math` (21/22), `p6_4868_math` (15/20), `p6_4870_math` (19/20), `p6_4871_math` (12/20), `p6_4898_math` (15/20), `p6_4901_math` (10/20), `p6_4904_math` (19/20), `p6_4907_math` (12/20). Each has a printed key, so the notes quote it.
  - The "understanding" papers (ฉบับที่ 2) mostly ask which expression computes an answer; those solvers record the expression's value, and the docstring names the option.
  - Left out, each listed in its commit: vocabulary, definitions, naming solids and nets, and picture-pattern wording (nothing to compute); items with no single answer (4871/4, 4898/4) or no option that models the data (4898/11, 4898/15); impossible or inconsistent data (4867/18 pie chart sums to 105%, 4871/11 rhombus with height 6 > side 5); underspecified items (4870/10 no figure, 4898/16 partial bag, 4901/1 rope).
  - `primary-6` stages now: 8 green, 140 new. Next: Primary 5 (15 generated, 1 extracted).
- Roonpii level papers, Primary 5 to Primary 1 (2026-12-11), 79 papers green, 1,479 of 1,675 items, levels `ป.5` to `ป.1`:
  - Primary 5: the 15 Salesian papers (`p5_4685_math` … `p5_4725_math`, 320 of 327) and the ASMOPSS Thailand 2022 national round (`p5_3434_math`, 28/30). Primary 4: 12 Salesian papers, 222 of 248. Primary 3: 11 Salesian papers, 206 of 231. Primary 2: 16 Salesian papers, 296 of 338. Primary 1: 21 Salesian papers (348 of 426), ASMOPSS 2022 (`p1_3538_math`, 21/30) and the LPMC contests No. 25 and No. 26 (`p1_11167_math` 23/30, `p1_10257_math` 28/30).
  - The Salesian and ASMOPSS papers print a key, so the notes quote it; the LPMC papers print none, so every answer there is derived by `solve` and confirmed by `check`.
  - Answers follow the earlier convention: values, not option numbers (fractions as (numerator, denominator), mixed units such as (hours, minutes) or (kilograms, grams) as tuples, comparisons as "<"/"="/">", "which is true" items as the option). "Which number sentence" items record the sentence's value.
  - Printed keys found wrong: `p4_4539` item 19 (divides the bill by 24 and leaves out กานดา; 3,120 baht recorded) and the worked solution of `p4_4503` item 21 (treats 2 h 15 min as 2.15).
  - Readings named in docstrings: `p5_3434` item 4 (5 n/7 read as a mixed number), `p5_4721` item 4 (interest on the year's total), `p3_4345` item 18, `p3_4354` item 3, `p4_4540` items 3, 4 and 10, `p1_10257` items 17 and 22.
  - Left out, each listed in its commit: story-matching items ("which word problem fits this number sentence"), vocabulary, naming shapes and solids, choosing a measuring tool, reading a value straight off a figure; items with no single answer (`p2_4152` 11, `p3_4355` 3, `p2_4175` 15, `p1_11167` 12); and underspecified ones (`p5_3434` 20, `p1_10257` 6, `p1_11167` 24 and 26).
  - Landed with a batch lander: each group runs the targeted batch once, then each paper is committed on its own.
  - Every Roonpii level paper from Secondary 3 down to Primary 1 that was at "generated" or "extracted" is now green.
  - Stages now: `primary-1` 24 green, `primary-2` 16, `primary-3` 11, `primary-4` 12, `primary-5` 16, `primary-6` 8; the rest of each level is still "new" (not transcribed).
- วิชาสามัญ คณิตศาสตร์ 1/2, Rathcenter edition, wave 1 (2026-12-11): the four March 2562 and 2563 papers are green, 120 of 120 items, level `ม.6`:
  - Sheets: `wichasaman19995_math` (Math 1, 2563), `wichasaman19996_math` (Math 2, 2563), `wichasaman19997_math` (Math 1, 2562) and `wichasaman19998_math` (Math 2, 2562). `docs/for_admin/sheet_digestion_wichasaman_sheets.py` builds each `sheet.json` from the bank digest, the solver docstrings and the claiming units' topics. Each item's note quotes the printed key.
  - Every printed answer is reproduced; no key errors. Answers are values, not option numbers; "which option" items record the option (an ordering such as 'c < b < a', the data set, the names in order), and interval options record (lo, hi).
  - Readings named in docstrings: 2562/1 item 22 (the shaded region lies between the parabolas on [0, 1], each through the other's vertex); 2562/2 item 16 (C is the chord end nearer A, so tan CÂB = 3, not 1/3); 2562/2 item 26 (the key uses the sample standard deviation, s = 3; the population value leaves 9 limes, not an option).
  - No new generators: the items are claimed by units whose sets already exist (wave 1's two new sets cover the rest).
- วิชาสามัญ คณิตศาสตร์ 1/2, Rathcenter edition, wave 2 (2026-12-11): the six มี.ค. 2561, ธ.ค. 2559 and ธ.ค. 2558 papers are green, 180 of 180 items, level `ม.6`:
  - Sheets: `wichasaman19999_math` (Math 1, มี.ค. 2561), `wichasaman20000_math` (Math 2, มี.ค. 2561), `wichasaman20001_math` (Math 1, ธ.ค. 2559), `wichasaman20002_math` (Math 2, ธ.ค. 2559), `wichasaman20003_math` (Math 1, ธ.ค. 2558) and `wichasaman20004_math` (Math 2, ธ.ค. 2558), built by the same `sheet_digestion_wichasaman_sheets.py`.
  - Every printed answer is reproduced; no key errors.
  - Readings named in docstrings:
    - 2561/1 item 8: percentile positions p(N + 1)/100.
    - 2561/2 item 19: the five graph options are read as lines and V shapes; only option 3 gives both solution sets.
    - 2561/2 item 29: "more than 10,000" excludes 10000 itself.
    - 2559/1 item 6: log(|x − 2|^(x − 5)) = 0, solutions 1, 3 and 5.
    - 2559/1 items 15 and 23: figure readings.
    - 2559/2 items 9, 16, 21 and 28: arrows, right angles, parabola signs and box plots; the box-plot mean statement is judged not to follow.
    - 2558/1 item 24: the integral runs from n to n(n + 2)/2.
    - 2558/2 items 5, 15 and 30: figure readings.
    - 2558/2 item 29: the sample standard deviation makes (9/7)s exactly 6.
- วิชาสามัญ คณิตศาสตร์ 1, Rathcenter edition, wave 3 (2026-12-11): the four January papers are green, 120 of 120 items, level `ม.6`:
  - Sheets: `wichasaman20005_math` (ม.ค. 2558), `wichasaman20006_math` (ม.ค. 2557), `wichasaman20007_math` (ม.ค. 2556) and `wichasaman20008_math` (ม.ค. 2555). `sheet_digestion_wichasaman_sheets.py` now says in `sheet.json` when a paper has fill-in items; earlier sheets rebuild unchanged.
  - Every printed answer is reproduced; no key errors.
  - Paper problems, named in docstrings:
    - 2556 item 16: no α, β in [−π, 0] meet the printed data (one angle comes out ≈ 0.318). The key's −π/3 follows the half-angle method, and the solver records that.
    - 2555 item 22: the printed table pairs Z = 0.17 with area 0.4554, which belongs to Z = 1.7. The entry is not used.
    - 2557 item 14: statement (ง) prints 25 where the true value is 0. The statement is false, as the key has it.
  - Readings and answer forms:
    - 2556 item 30: the f′ graph, read as a polyline.
    - 2556 item 12: the answer records a = 660, which lies in the keyed interval.
    - 2555 item 15: the ellipse is recorded as (h, k, a², b²).
    - 2555 item 21: the answer is the statistic's name.
    - 2555 item 28: the answer is the number of the false statement.
    - 2558 item 29 and 2557 item 25 have formula answers, evaluated at sample values.
  - No new generators.
- PAT 1, Rathcenter edition, wave 1 (2026-12-25): the three February papers are green, 135 of 135 items, level `ม.6`:
  - Sheets: `pat1_2561_math`, `pat1_2562_math` and `pat1_2563_math`, built by `docs/for_admin/sheet_digestion_pat1_sheets.py`.
  - Every printed answer is reproduced; no key errors.
  - Paper problem: 2562 item 28 prints area 0.4545 for Z = 1.70, which should be 0.4554. The entry is not used.
  - Readings and answer forms:
    - Items asking which statements are true are recorded as their letters (`กค`), or `ไม่มี`.
    - Items asking which interval contains a solution set record the ends of the set itself.
    - 2561 item 42 puts Q₃ at position 3N/4 (grouped data).
    - 2562 item 30 and 2563 item 35 give a regression table of symbols only; `check` builds data to fit it.
    - 2562 item 28 and 2563 item 45 use the printed normal table; `check` uses the error function, with a wider `TOL`.
  - No new generators.
- PAT 1, Rathcenter edition, wave 2 (2026-12-25): March 2559, October 2559 and March 2560 are green, 135 of 135 items, level `ม.6`:
  - Sheets: `pat1_2559_mar_math`, `pat1_2559_oct_math` and `pat1_2560_math`.
  - Every printed answer is reproduced; no key errors.
  - Points about the papers, named in docstrings:
    - มี.ค. 2560 item 14: the key (all false) relies on data that are all equal, which the stem allows. If the data are not all equal, ก and ข hold.
    - มี.ค. 2559 item 27: x is predicted from y, so the key regresses x on y (5.86). Regressing y on x and solving back gives 5.94, which is choice 1.
    - มี.ค. 2559 item 6 (ข) is printed as B = (A ∪ B) ∪ (B ∩ C). With (A ∪ B) ∩ (B ∪ C) it would be true and the answer would be choice 2; the key (choice 5) fits the printed form.
  - Answer forms: as in wave 1; curves are recorded as coefficients in the order the docstring gives.
  - No new generators beyond the set above.
- PAT 1, Rathcenter edition, wave 3 (2026-12-25): November 2557, March 2558 and October 2558 are green, 135 of 135 items, level `ม.6`:
  - Sheets: `pat1_2557_nov_math`, `pat1_2558_mar_math` and `pat1_2558_oct_math`.
  - Every printed answer is reproduced; no key errors.
  - Points about the papers, named in docstrings:
    - ต.ค. 2558 item 37 contradicts itself (the two equal sums force every term to be 51, but a₁₀₀ = 200). The key prints "-"; the solver looks for a sequence and answers "ไม่มีคำตอบ".
    - ต.ค. 2558 item 44: no real data have the printed figures (SD 16 needs Σxᵢxᵢ₊₁ = 393.5, above Σxᵢ² = 214). The key's 78.7 follows the algebra. Do not build a generator from these figures.
    - ต.ค. 2558 item 31 takes every student to like at least one subject, which the stem does not say.
    - มี.ค. 2558 item 36 asks a − b > 1 for all a, b in A, which fails for a = b, so the key is 0. The intended |a − b| > 1 gives 26 (a variant of the solver).
    - พ.ย. 2557 item 25: the key (both false) relies on data that are all equal. If the data are not all equal, ก holds.
    - พ.ย. 2557 items 17 and 24 need signed intercepts and a least-squares line; the stems do not say so.
  - Answer forms: as in waves 1 and 2.
  - No new generators beyond the two sets above.
- PAT 1, Rathcenter edition, wave 4 (2026-12-25): March 2556, March 2557 and April 2557 are green, 140 of 140 items, level `ม.6`:
  - Sheets: `pat1_2556_mar_math`, `pat1_2557_mar_math` and `pat1_2557_apr_math`.
  - Every printed answer is reproduced; no key errors.
  - Points about the papers, named in docstrings:
    - มี.ค. 2556 item 27 is one equation in two positive numbers and does not fix x + y (x = y ≈ 78.46 also fits). The key's 20 needs the exponent of 5 to be 0; the solver adds that condition. State it in any generator.
    - เม.ย. 2557 item 9 (keyed "9*") lacks the condition A > 1. With A = 1/4 no choice is right (a variant of the solver).
    - มี.ค. 2557 item 30 leaves E out of the list of different digits. The key's 13 needs all ten to be different; otherwise 15 is also possible.
  - Answer forms: as in waves 1 to 3.
  - No new generators beyond the two sets above.
- PAT 1, Rathcenter edition, wave 5 (2026-12-25): December 2554, March 2555 and October 2555 are green, 150 of 150 items, level `ม.6`:
  - Sheets: `pat1_2554_dec_math`, `pat1_2555_mar_math` and `pat1_2555_oct_math`.
  - Every printed answer is reproduced; two items are faulty in the paper itself, as the keys also show.
  - Points about the papers, named in docstrings:
    - ธ.ค. 2554 item 11: none of the four choices is right, and the key prints "(1.25)". That value needs whole numbers of bags; with real numbers B = 0 already gives 750. Do not build a generator from these figures.
    - ธ.ค. 2554 item 12 depends on its figure; the docstring gives the angles.
    - ต.ค. 2555 item 15 contradicts itself (|w⃗ − v⃗|² is 12, but |u⃗|² has to be 16). The key prints "-"; the solver answers "ไม่มีคำตอบ".
    - ต.ค. 2555 item 10: no x exists, as the right side is negative and arcsec is not. The key's 13/16 uses the right side itself as the angle.
  - Answer forms: as in waves 1 to 4.
  - No new generators beyond the two sets above.
- PAT 1, Rathcenter edition, wave 6 (2026-12-25): March, July and October 2553 and March 2554 are green, 200 of 200 items, level `ม.6`:
  - Sheets: `pat1_2553_mar_math`, `pat1_2553_jul_math`, `pat1_2553_oct_math` and `pat1_2554_mar_math`.
  - Every printed answer is reproduced.
  - Points about the papers, named in docstrings:
    - ก.ค. 2553 item 36: the profit is negative for every number of dolls and largest at 0, as the key says. The 200 that was probably meant is only a local maximum.
    - ต.ค. 2553 item 45 and มี.ค. 2554 item 23 are not fixed by their data. The keys need the rule mean − mode = 3(mean − median) and marks spread evenly over the class.
    - มี.ค. 2554 item 5: the stem leaves f(−1) open, and the keyed choice needs f(−1) = −1.
    - มี.ค. 2554 item 22: the key takes the five bags as different.
    - มี.ค. 2554 item 26: the 250 who do not play tennis are counted among the 720 who play a sport.
    - มี.ค. 2554 item 49 contradicts itself. The key prints "-"; the solver answers "ไม่มีคำตอบ".
    - มี.ค. 2553 item 49 and ก.ค. 2553 items 45 to 48 depend on their figures; the docstrings describe them.
  - Answer forms: as in waves 1 to 5.
  - No new generators beyond the set above.
- PAT 1, Rathcenter edition, wave 7 (2026-12-25): March, July and October 2552 are green, 150 of 150 items, level `ม.6`:
  - Sheets: `pat1_2552_mar_math`, `pat1_2552_jul_math` and `pat1_2552_oct_math`.
  - Every printed answer is reproduced.
  - Points about the papers, named in docstrings:
    - ก.ค. 2552 item 17: the ellipse is not fixed by the stem. The key needs its centre at the origin; foci (0.6, ±0.8) would make choice 3 right.
    - ก.ค. 2552 item 27: no such z₁ and z₂ exist. The key's 3 comes from the formal identity.
    - ก.ค. 2552 item 45: the mean of X can be ±0.5; the key takes +0.5, as an amount is not negative.
    - ต.ค. 2552 items 17 (42/55) and 23 (852): the right answer is not among the choices. The key prints the values in brackets.
    - ต.ค. 2552 item 40: the key's ⁴√32 needs a positive common difference.
    - ต.ค. 2552 item 49: no whole number of people fits. The key prints "-"; the solver answers "ไม่มีคำตอบ". Class middles 5, 15, … would give 60.
  - Answer forms: as in waves 1 to 6.
  - No new generators.
- A-NET, Rathcenter edition, wave 8 (2026-12-25): the 2549, 2550, 2551 and 2552 papers are green, 140 of 140 items, level `ม.6`:
  - Sheets: `anet_2549_math`, `anet_2550_math`, `anet_2551_math` and `anet_2552_math`.
  - Every printed answer is reproduced.
  - Points about the papers, named in docstrings:
    - มี.ค. 2550 items 20 (0.125) and 22 (112/3): the right answer is not among the choices. The key prints the values in brackets.
    - มี.ค. 2550 item 28: the key's 2.09 uses the given log₂ 3 = 1.59; the exact logarithm would give 2.08.
    - มี.ค. 2550 item 33: the key needs real a, b and c, which the stem does not say.
    - มี.ค. 2552 item 18: 1/(3n) is as printed, not 1/3ⁿ; the key's 13/9 fits it.
  - Answer forms: as in the PAT 1 waves.
  - No new generators.
- สมาคมคณิตฯ ม.ปลาย, Rathcenter edition, wave 9 (2026-12-25): the papers of 2554 to 2562 and 2566 to 2568 are green, 381 of 381 items, level `ม.6`:
  - Sheets: `samakhom_m6_2554_math` to `samakhom_m6_2562_math` and `samakhom_m6_2566_math` to `samakhom_m6_2568_math`; written by `docs/for_admin/sheet_digestion_samakhom_sheets.py`.
  - The printed key is wrong on four items, and the solvers give the corrected answer:
    - 2558 item 28: √7 (key 7, the square).
    - 2560 item 3: 4 pairs (key ค, 6; its own working counts 4).
    - 2560 item 25: 1/10 (key 1; its own working gives 0.1).
    - 2561 item 6: f, g and h are all one-to-one and onto (key ง, none).
  - Items without a usable printed answer:
    - 2554 item 10: no choice is right and the key prints "-"; the answer is (√3 ± 1)/√2.
    - 2555 item 27: a number is missing in print; key and solver say "โจทย์ไม่ครบ".
  - Readings and assumptions, named in docstrings:
    - 2556 item 9: the key needs Y = a + bX as a fitted line; an exact line would give choice 3.
    - 2556 item 24: the cars stand in a ring.
    - 2557 item 2: the printed det(A − B) = 2557 is impossible; the key's 1 uses only that it is not 0.
    - 2557 item 28: the condition is on x − y as printed, without absolute value.
    - 2559 item 31: 8 is the least over all n.
    - 2560 item 2: กนกอร is taken to be a woman.
    - 2561 item 2: "unless" is read as in the key; item 26: layers without end; item 32: 10 of 10 tickets are drawn, probably a misprint, so 0.
    - 2562 item 16: (5995, 55) fits as well.
    - 2566 item 5: a > 0; item 8: the two months are independent.
    - 2567 item 18: ℕ starts at 1.
    - 2568 item 10: two boxes without putting back; item 13: quartiles by the (n + 1) rule.
  - Answer forms: as in the PAT 1 waves.
  - No new generators.

### 2026-12-25 — POSN 2560 biology, wave 1 (10 questions) and the illustration kit

- First biology paper. Ten solvers with independent checks and three variants each, ten generators (`biology.posn2560_q01` …), ten knowledge units in `otk/knowledge/biology/`. Nine printed questions' answers were matched to a printed option; q7 is recast as reading the proton path from a plate.
- Paper problem: q17 crosses "long red × long red", which cannot give 40:10:10:40; the generator uses a test cross.
- **Illustrations.** `otk/pictures/illustration.py` is a small kit for textbook-style plates: shapes are masks, lit from a blurred height map, drawn at twice the final size. `otk/pictures/cell_pictures.py` uses it for six families (animal cell, plant cell, meiosis panels, ATP organelles, osmosis, linkage), at 1200 px. All are original drawings; no exam artwork ships. Use the kit for new biology pictures. The older school-biology pictures (cells, flower, plant, digestive, breathing, heart, skeleton, food webs and chains; 34 in all) were redrawn with it in `otk/pictures/body_pictures.py`, under the same ids and numbering, so no question changed. In the forest web the C→F arrow used to run behind E; links now curve round an organism in the way.
- **PDF renderer.** In the printed-choices layout a picture at least 1200 px wide now gets up to 0.22 of the page height and 0.8 of the column. Symbols a Thai font lacks (→, ⁺, ₂) now fall back to DejaVu Sans instead of printing as boxes.
- Cue audit: q16 leaned on "short and short" and q20's answer was always the closest to the others; both were redrawn, and all ten are clear.
- Found, not changed: `tu3848_math` q29 raises `Singular matrix` on this machine (numpy), so `bank scan` wants to move that sheet from `green` to `generated`. The index line was kept at `green`.

### 2026-12-25 — POSN 2560 biology, wave 2 (questions 3, 6, 8–11, 13, 14, 18, 19)

- Ten solvers, generators and knowledge units; questions 1–20 are complete. Every answer matches one printed option.
- Seven new plate families in `otk/pictures/process_pictures.py` (specs in `otk/sets/_support/process_diagrams.py`): cell junctions, a respiration map, polysaccharide chains, steroid formulas, membrane transport, pooled pedigrees and a polygenic F2 chart. Questions 6, 9 and 10 are text only.
- The steroid plate is drawn from a bond list, and the Q13 check counts that list's atoms against the real molecular formulas.
- Statement questions 3, 9, 10 and 19 are recast as reading a plate or counting, so an answer can be computed; Q18 uses pooled families so each of the four inheritance patterns can be right.
- Cue audit clear for all ten. Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 3 (questions 21–30)

- Ten solvers, generators and knowledge units on digestion and the blood; questions 1–30 are complete. Every answer matches one printed option.
- Eight new plate families in `otk/pictures/physiology_pictures.py` (specs in `otk/sets/_support/physiology_diagrams.py`): gastric gland, flow curves along the vessels, carbon dioxide transport, heart valves, spun blood, clotting, a glucose curve and a map of the circulation. Questions 22 and 24 are text only.
- The heart valve plate reuses the school heart (`heart_art` in `body_pictures.py`); the school picture checked is byte-identical. `Canvas.crop` can now also cut from the top.
- Paper problem: q22 gives enterokinase as the enzyme for disaccharides, but it activates trypsinogen; the generator avoids it.
- A tall plate prints small, so the circulation map has larger lettering.
- Cue audit clear for all ten.
- Full suite run, as the picture kit changed: 103,426 passed, 1 failed (`tu3848_math` q29, the known `Singular matrix` problem).

### 2026-12-25 — POSN 2560 biology, wave 4 (questions 31–40)

- Ten solvers, generators and knowledge units on plants; questions 1–40 are complete.
- Eight new plate families in `otk/pictures/plant_pictures.py` (specs in `otk/sets/_support/plant_diagrams.py`): plant movements, hormone routes, a stoma opening or closing, the life cycle, a cut log, root and stem sections, an embryo sac and a cut fruit. Questions 34 and 40 are text only.
- Paper problem: q35 has two options that hold, meiosis before fertilisation (ก) and gametes made by mitosis (ข). ก is recorded; the generator asks for a numbered step of the cycle, so only one answer is possible.
- Cue audit clear for all ten. Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 5 (questions 41–50)

- Ten solvers, generators and knowledge units on nerves, the brain and the senses; questions 1–50 are complete.
- Ten new plate families in `otk/pictures/nerve_pictures.py` (specs in `otk/sets/_support/nerve_diagrams.py`): action potential, synapse, embryo brain, invertebrate nervous systems, human brain, vertebrate brains, semicircular canal, cochlea, eye and ear. The region areas in the vertebrate brains follow rounded illustrative shares, not measurements.
- Paper problems, each named in its docstring: q41's best option has the Na⁺-K⁺ pump shut, though it never stops; q45 (cerebellum or cerebrum), q49 (retina or fovea) and q50 (incus or stapes) each have a second defensible option. The generators avoid all four.
- Checks by another route: q47 simulates the fluid's drag, q48 uses Greenwood's frequency map, q49 adds lens powers.
- Cue audit: q42 gave hyperpolarization two times in three; a fourth ion balances it. All ten are clear.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 6 (questions 51–60)

- Ten solvers, generators and knowledge units on the history and diversity of life; questions 1–60 are complete.
- Eight new plate families in `otk/pictures/diversity_pictures.py` (specs in `otk/sets/_support/diversity_diagrams.py`): rock layers, four cells, protist reproduction, fungal spores, spore plants, arthropods, a tree of animal phyla and a tree of vertebrates. q53 (ribosome sizes) and q57 (kinds of spore) are text only.
- Paper problem: q56 has no exact option, as spores at the branch tips fails for Isoetes; ข (A, C, D) is recorded as the only option without the false statement B.
- q56's first stem (single-vein leaves) also fitted the horsetail; it now asks for sporangia borne on leaves.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 7 (questions 61–70)

- Ten solvers, generators and knowledge units on the kidney, acid-base balance, heat-making hormones and DNA; questions 1–70 are complete.
- Ten new plate families: `otk/pictures/homeostasis_pictures.py` (urine steps, nephron, acid-base map, cold response, pH graph) and `otk/pictures/gene_pictures.py` (DNA, replication fork, transcription, translation, cloning). The pH graph is computed from the Henderson-Hasselbalch equation and a buffer line of 30 mmol/L per pH unit.
- Paper problems: q61 prints "excretion" where secretion may be meant (ก recorded; ง if so); q62's aldosterone acts on the distal tubule and the collecting duct, both options (ค recorded). The generators avoid both.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 8 (questions 71–80)

- Ten solvers, generators and knowledge units on plant tissues and photosynthesis; questions 1–80 are complete.
- Ten new plate families: `otk/pictures/tissue_pictures.py` (root growth, cell walls, stem section, organ sections, phloem) and `otk/pictures/photosynthesis_pictures.py` (chloroplast, light curves, pigment spectra, sugar route, sun and shade leaves). The light curves and spectra are computed from rounded illustrative constants, not measurements.
- Paper problem: q80's ก (more chlorophyll per leaf area in the sun) also holds for some plants; ข (carotenoids) is recorded, and the generator leaves total chlorophyll out.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 9 (questions 81–90)

- Ten solvers, generators and knowledge units on plant transport, osmosis and human reproduction; questions 1–90 are complete.
- Ten new plate families: `otk/pictures/transport_pictures.py` (sap flow, nutrient shortage, water loss, onion skin, potato strips) and `otk/pictures/reproduction_pictures.py` (ovary, pregnancy hormones, sperm line, hormone sources, sperm chromosomes). The water-loss and hormone curves and the potato masses are illustrative, not measurements.
- Paper problems: q81's ง is loosely worded; q86's ข can be argued, as small follicles remain in pregnancy; q87's ค is recorded although the placenta makes nearly all the progesterone by month 5.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 10 (questions 91–100)

- Ten solvers, generators and knowledge units on animal embryos, the placenta, populations and ecosystems; questions 1–100 are complete.
- Ten new plate families: `otk/pictures/embryo_pictures.py` (blastulas, hen's egg, germ layers, placenta, embryo stages) and `otk/pictures/ecology_pictures.py` (species pairs, age structure, logistic growth, water cycle, pyramids). The age groups, growth curve and pyramid amounts are illustrative, not measurements.
- Paper problem: q97's ก (birth and death) would also be right if it said rates; ข (age structure) is recorded.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 11 (questions 101–110)

- Ten solvers, generators and knowledge units on biomes, pollution, shivering, behaviour and Mendel's laws; questions 1–110 are complete.
- Ten new plate families: `otk/pictures/environment_pictures.py` (climate graphs, pond changes, haemoglobin gases, shivering path, animal behaviour) and `otk/pictures/mendel_pictures.py` (pea cross, hand pollination, Punnett squares, seed trays, pen boxes). The climate values are rounded typical ones, not station records; the seed trays show exact expected shares.
- Paper problems: q104's ค (skin) is recorded because its receptors act first, although the brain starts the shivering; q106's ข says "every trait", which is too strong; q108's ข (testcross and law 1) can be argued; q110's ง does not say how the colours fall, so ข is recorded.
- `test_every_family_draws_a_png` now runs one test per picture family, with the same checks, so the families are drawn in parallel.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 12 (questions 111–120)

- Ten solvers, generators and knowledge units on extensions of Mendel's laws, sedimentary rock, mutation and evolution; questions 1–120 are complete.
- Ten new plate families: `otk/pictures/inheritance_pictures.py` (pollen mother cells, places of genes, beetle alleles, flower dominance, blood groups) and `otk/pictures/evolution_pictures.py` (rock cement, chromosome changes, evidence, birds' bills, allele drift). The drift graphs are simulated from fixed seeds; the birds are invented, not real species.
- Paper problem: q116's ง (aluminium oxide) is not a usual cement of sedimentary rock either; ค (manganese sulfate, which is soluble) is recorded.
- Targeted batch run; the full suite was not, as no shared code changed.

### 2026-12-25 — POSN 2560 biology, wave 13 (questions 121–130): paper complete

- Ten solvers, generators and knowledge units on hormones, muscle, cilia, movement and pheromones; all 130 questions are complete.
- Ten new plate families: `otk/pictures/hormone_pictures.py` (signal routes, pituitary targets, body glands, cortisol levels, gland removal, height curves) and `otk/pictures/movement_pictures.py` (muscle signal, cilium section, animal movement, scent signals). Hormone levels, blood values and heights are illustrative, not measurements.
- Paper problem: q128's ค (earthworm) can be argued, as dynein also works inside most animal cells; ข (paramecium) is recorded.
- Full suite on the finished paper: 105,161 passed, 272 skipped, 3 failed. Two were fixed and their test files rerun: the finished paper's bank note still said PARTIAL, and q51's mistake keys had capital letters (now lower case; its golden hash was re-recorded, its stems and choices are unchanged). The third, `tu3848_math` q29 (singular matrix), predates this paper and is still open.
- `test_mistakes.py` is not in the per-wave batch, so q51's keys went unnoticed from wave 6; run it whenever a wave adds named mistakes.

### 2026-12-29 — วิชาสามัญ คณิตศาสตร์ 1/2, OneClickMath edition, wave 4: เม.ย. 2564 and มี.ค. 2565

- The last three วิชาสามัญ papers in the bank's upper-secondary folder are green, 90 of 90 items, level `ม.6`: `wichasaman19980_math` (Math 1, เม.ย. 2564), `wichasaman19981_math` (Math 1, มี.ค. 2565) and `wichasaman19991_math` (Math 2, มี.ค. 2565). Items 1–25 have five options; 26–30 are fill-in.
- These files print no answer key. 86 questions also stand in the Rathcenter chapter worksheets (`กสพท คณิต1/2 (…)`), and 85 have a usable key there; every one agrees. `sheet_digestion_wichasaman_sheets.py` compares them at build time and records the source in each item's note. The other five rest on the solver and its check alone: Math 1 เม.ย. 2564 item 6; Math 1 มี.ค. 2565 items 2 and 13; Math 2 มี.ค. 2565 items 13 and 14.
- Knowledge: `sheet_digestion_wichasaman_wave4.py`. One new unit, `math.stats.data-types` (primary or secondary, quantitative or qualitative data), covered by existing sets. No new generators.
- Readings named in docstrings: 2564/1 item 4 and 2565/1 item 20 use the printed normal table (`check` uses the exact distribution, with a wider `TOL`); 2564/1 item 29 is the population variance; 2564/1 item 30 asks for the smallest solution though only one exists; 2565/2 items 18 and 20 use quartile positions r(n + 1)/4.
- The other วิชาสามัญ files still "new" (`19975`–`19979`, `19986`–`19990` and the `103…` scans) look like other editions of sittings already green; `4242564-2564.pdf` holds the เม.ย. 2564 Math 1 questions again.

### 2026-12-29 — พรีโอลิมปิก คณิตศาสตร์, southern border provinces, 2565–2568

- The four camp selection papers in the bank's upper-secondary folder are green, 340 of 340 items: `preolympiad30891_math` (2565, 80), `preolympiad30890_math` (2566, 80), `preolympiad30886_math` (2567, 100) and `preolympiad30894_math` (2568, 80). All items have four options (ก ข ค ง, written (1)–(4)). The content is ม.1–ม.3 with some ม.4–ม.5, so the sheets are filed as level `ม.3`.
- No paper prints an answer key and no other sheet holds these questions: every answer rests on its solver, a separate check, and a second read of the transcript against the page.
- Knowledge: `sheet_digestion_preolympiad.py` (one unit per question) and `sheet_digestion_preolympiad_sheets.py` (sheet records). Eleven new units in seven `preolympiad-*` files, mostly skills whose problem sets existed but had no unit.
- New sets: `math.factorial_prime_power_m1` (2567/22), `math.incircle_right_triangle_m3` (2566/77, 2568/74; it also covers the older unit `math.entrance.incircle-right-triangle`) and `math.tangent_secant_length_m3` (2566/78). Checks: `test_math_bank_preolympiad.py`.
- Defective questions, noted on the item: 2565/44, 2566/55 and 2568/20 have no fitting option; 2566/27 and 2568/42 have two; 2567/19 is not determined; 2568/19 has three wrong conclusions where one is asked for.
- Readings chosen, also on the item: 2565/16, 2565/20, 2565/50, 2566/46, 2566/52, 2566/57, 2567/11, 2567/88, 2567/89, 2568/40, 2568/51.

### 2026-12-29 — A-Level คณิตศาสตร์ประยุกต์ 1, OneClickMath edition, มี.ค. 2566–2569

- Four papers are green, 120 of 120 items, level `ม.6`: `alevel19982_math` (2566), `alevel19983_math` (2567), `alevel19984_math` (2568) and `alevel19985_math` (2569). Items 1–25 have five options; 26–30 are fill-in.
- These files print no answer key, but every item has one elsewhere in the bank and all agree with the solvers. 59 of the 60 questions of 2566 and 2567 are keyed in the Rathcenter chapter worksheets (`A-level 1 (มี.ค. 256x/n)`; the text layer lost the option number of 2567/23, whose worked solution says 2). Other copies also print keys: `12-A-Level-1-2566-PDF.pdf` and `7-A-Level-1-2567-PDF.pdf` (another order, matched by hand), `23521-…2568-30.pdf` with `4-A-Level-1-2568.pdf`, and `1-A-Level-1-2569.pdf` (same order). `sheet_digestion_alevel_math1_sheets.py` compares the same-order copies and the worksheets when it builds the records.
- Knowledge: `sheet_digestion_alevel_math1.py`. Two new units for skills that had sets but no unit: `math.trig.sine-rule` and `math.logic.argument-validity`. No new generators.
- Paper problem: 2567/10 prints "x = −4, 1" where x ≠ −4, 1 is meant (the other copy is right).
- Readings, also on the item: 2566/18 counts guests as different people; 2566/23 and 24 are unlabelled graphs read by proportion; 2567/5 is the population variance; 2568/25 uses the dashed tangent, although the drawn curve has a corner there; 2568/30 allows one subject to a half-day.
- The other copies of these four sittings in `secondary-6/` (also `23533`, `23564`, `30669`, `30677`, `409600`, `409626`) are still "new"; the last six were not compared.

### 2026-12-29 — A-Level คณิตศาสตร์ประยุกต์ 2, มี.ค. 2566–2569

- Four papers are green, 120 of 120 items, level `ม.6`: `alevel19992_math` (2566), `alevel19993_math` (2567) and `alevel19994_math` (2568) from the OneClickMath edition, and `alevel23413_math` (2569) from the TCAS paper. Items 1–25 have five options; 26–30 are fill-in.
- Keys: the TCAS paper prints its own (PDF p. 27). For the others the keys of `409661-A-Level-2-2566.pdf`, `4242573-2-A-Level-2567.pdf` (items 27–30 in another order) and `5436-A-Level-2-2568.pdf` were used, with 53 items of 2566 and 2567 also keyed in the Rathcenter chapter worksheets (`A-level 2 (มี.ค. 256x/n)`). All agree with the solvers; `sheet_digestion_alevel_math2_sheets.py` compares them when it builds the records.
- The 2568 key gives free marks for items 4 and 9. As printed, each has exactly one right option ((1) and (4)), which the solvers give; the reason for the free marks is not stated in the bank.
- Knowledge: `sheet_digestion_alevel_math2.py`. One new unit, `math.stats.population-inference` (2567/18 and 21), and one new set for it, `math.descriptive_or_inferential_m6`; the older set `math.population_or_sample_m6` had no unit.
- Paper problems: the dividing lines of the figure in 2567/10 do not meet as printed, and are read as meeting; 2567/27 does not say clearly who tosses for whom (both readings give 1/2).
- Readings, also on the item: 2566/24 percentile place k(n + 1)/100; 2566/30, 2567/26 and 2568/30 population variance; 2567/14 the two parts of the deposit compound apart; 2567/20 every student answers all five questions; 2568/12 deposits at the start of the month; 2568/14 skew judged from mean, median and mode; 2568/25 and 2569/28 quartile place r(n + 1)/4; 2569/2 ⊂ allows equality; 2569/14 10,000 baht replaces 6,000 from year 21.
- The other copies of these sittings in `secondary-6/` (`20066`, `20068`, `20077`, `23562`, `4242565`, `4242575` and the key sources above) are still "new"; apart from the keys they were not compared item by item.

### 2026-12-29 — O-NET คณิตศาสตร์ ม.6, school years 2559, 2560 and 2563

- Three papers are green, 112 of 112 items, level `ม.6`: `onet103114_math` (sat ก.พ. 2560, 40 items), `onet103096_math` (มี.ค. 2561, 40) and `onet20012_math` (มี.ค. 2564, 32). File names give the school year. Fill-in items: 33–40, 29–40 and 25–32; the rest have five options.
- `20012-O-NET-.6-2563-32-The-Progress.pdf` has a wrong cover ("9 วิชาสามัญ 64 คณิตศาสตร์ 2"); inside is the O-NET paper.
- Keys: the first two files end with a filled-in answer sheet, and all 80 answers agree with it. The third prints no key; 30 of its items are keyed in the Rathcenter chapter worksheets (`O-NET (<sitting>/n)`) and agree, and items 5 and 6 rest on the solver and its check. `sheet_digestion_onet_m6_sheets.py` compares both when it builds the records.
- Knowledge: `sheet_digestion_onet_m6.py`; 12 items had no worksheet twin and are mapped by hand. No new units or generators.
- Readings, also on the item: 2564/23 compares spread by the coefficient of variation, as the worksheet key does (s alone gives the reverse order), and prints x₅ where set 1 has 8 values; percentile and quartile places are k(n + 1)/100 and r(n + 1)/4.
- The scanned O-NET papers in `secondary-6/` (`103073`, `27098`, `27103`, `7783`, `103128`, `103143`, `103154`) are still "new".

### 2026-12-29 — O-NET คณิตศาสตร์ ม.6, school years 2562, 2564 and 2568 (scans)

- Three scanned papers are green, 90 of 90 items, level `ม.6`: `onet103073_math` (sat 29 ก.พ. 2563, 40 items), `onet27103_math` (26 ก.พ. 2565, 25) and `onet7783_math` (school year 2568, no date printed, 25). Fill-in items: 33–40, 21–25 and 21–25; 2568/1 is three yes/no statements; the rest have five options.
- Each file ends with a filled-in answer sheet, and all 90 answers agree with it.
- `27098-O-NET-.6-2563-04-64.pdf` is the original scan of the paper digested from `20012` (มี.ค. 2564). It is marked ignored, but its answer sheet confirms all 32 answers of `onet20012_math`, including items 5 and 6, which had no key before.
- Knowledge: the same two scripts as above, `sheet_digestion_onet_m6.py` and `sheet_digestion_onet_m6_sheets.py`; 32 of the 90 items had no worksheet twin and are mapped by hand. One new unit, `math.logic.simple-proposition` (2568/3), with one new set, `math.simple_proposition_m4`.
- Readings, also on the item: ก.พ. 2563/28 is the sample deviation (n − 1), which is the only one among the options; ก.พ. 2565/15 is the population deviation, as the answer sheet has it; 2568/1 lets A ⊂ B include A = B; the bars of ก.พ. 2565/25 are read off the scale.
- The O-NET papers `103154` (2551), `103143` (2552) and `103128` (2553) followed in the next entry.

### 2026-12-29 — O-NET คณิตศาสตร์ ม.6, school years 2551–2553

- Three papers are green, 120 of 120 items, level `ม.6`: `onet103154_math` (sat 21 ก.พ. 2552), `onet103143_math` (20 ก.พ. 2553) and `onet103128_math` (19 ก.พ. 2554, a scan), 40 items each. The options are four, not five. Fill-in items: none, 37–40 and 21–40.
- **No key**: the files print none and the Rathcenter worksheets do not hold these sittings. Every answer rests on its solver and separate check; the record of each item says so.
- One answer to compare if an official key turns up: ก.พ. 2553/25 asks which set is a sample space of the measured heights. Taken strictly (exactly the possible results) it is S only, option 2, as recorded; if a larger set also counts, it is S and T, option 1. A web search summary gave option 2 from one unofficial solution; that page could not be opened to confirm it.
- Knowledge: the same two scripts as above; all 120 items are mapped by hand. Three new units, each with a new set: `math.stats.skew` (`math.skew_from_averages_m6`), `math.probability.random-experiment` (`math.random_experiment_m4`) and `math.stats.decision-process` (`math.statistics_steps_m6`).
- Readings, also on the item: percentile place k(n + 1)/100; ก.พ. 2554/22 takes every student to like at least one of the three hobbies, which the paper does not say; ก.พ. 2554/37 is the population deviation, the only one with a solution; ก.พ. 2552/32 and 34 and ก.พ. 2553/36 are judged from definitions, not computed.

### 2026-12-30 — Entrance คณิตศาสตร์ 1 and 2, ต.ค. 2547 and มี.ค. 2548

- Four papers are green, 140 of 140 items, level `ม.6`: `entrance15359_math` (Math 1, sat 12 มี.ค. 2548), `entrance15374_math` (Math 2, 11 มี.ค. 2548), `entrance15360_math` (Math 1, 15 ต.ค. 2547) and `entrance15375_math` (Math 2, 14 ต.ค. 2547), all from the retyped PhetCH edition. Items 1–10 are fill-in; part 2 is printed 1–25 again with four options, and is counted on here as 11–35.
- **No key**: every answer rests on its solver and separate check; the record of each item says so.
- `19964` and `19969` are scans of the originals of the two Math 1 papers. They print no key and are marked ignored, but the transcripts were compared with them. No scan of the two Math 2 papers was found in the bank.
- Paper problems: the original of Math 1 มี.ค. 2548/18 leaves "= 0" out of an equation (the retyped copy adds it); the retyped copy of Math 1 ต.ค. 2547/11 misprints ค.ร.น. as ห.ร.ม. in option 2, which would make two options false, so the scan's wording is used.
- Knowledge: `sheet_digestion_entrance_old.py`, all items mapped by hand; records by `sheet_digestion_entrance_old_sheets.py`. Three new units: `math.stats.standard-score` (seven older sets had no unit), `math.stats.grouped-median` with the new set `math.median_grouped_table_m6`, and `math.stats.coefficient-of-range` with the new set `math.coefficient_of_range_m6`.
- Readings, also on the item: Math 1 มี.ค. 2548/31 "m เป็นจำนวนคี่" means f(2) is any odd number; Math 2 มี.ค. 2548/31 gives no chance for a friend to accept, taken as 1/2 each and independent; Math 2 มี.ค. 2548/34 percentile place k(n + 1)/100; deviations and variances divide by n; Math 2 ต.ค. 2547/4 uses one constant of integration on both sides of 0.
- Next in `secondary-6/`: the retyped Entrance papers `15361`–`15372` and `15376`–`15384` (sittings 2541–2547), then `15385`–`15406` (พ.ศ. 2520–2541). The scans `19936`–`19973` are probably their originals; check before marking.

### 2026-12-30 — Entrance คณิตศาสตร์ 1 and 2, ต.ค. 2546 and มี.ค. 2547

- Four papers are green, 144 of 144 items, level `ม.6`: `entrance15361_math` (Math 1, sat 10 มี.ค. 2547), `entrance15376_math` (Math 2, 9 มี.ค. 2547), `entrance15362_math` (Math 1, 10 ต.ค. 2546) and `entrance15377_math` (Math 2, 9 ต.ค. 2546), all from the retyped PhetCH edition. Items 1–8 are fill-in; part 2 is printed 1–28 again with four options, and is counted on here as 9–36.
- **No key**: every answer rests on its solver and separate check; the record of each item says so.
- `19936`, `19938` and `19947` are scans of the originals of `15361`, `15362` and `15377`. They print no key and are marked ignored, but the transcripts were compared with them. No scan of `15376` was found. `19937` is the original of Math 1 sat 12 มี.ค. 2546 (`15363`), still "new".
- Paper problems: Math 1 ต.ค. 2546/16 prints y = 1 − 8(x − 2)², with which no option is right, in the original too; the answer (option 3) reads it as (x − 2)² = −8(y − 1), and option 3 is (−1, −1) as in the scan, where the retyped copy has (−1, 1). Math 2 มี.ค. 2547/34 gives a mean deviation of 14.4 with a standard deviation of 3, which no data can have; only the mean, 14.4/1.2 = 12, is used.
- Knowledge: the same two scripts as above, all items mapped by hand. Four new units: `math.stats.quartile-deviation`, `math.stats.simple-price-index` and `math.stats.real-income`, each with a new set (`math.quartile_deviation_m6`, `math.simple_price_index_m6`, `math.real_income_m6`), and `math.stats.mean-deviation`, whose set `math.mean_absolute_deviation_m6` had no unit.
- Readings, also on the item: quartile place r(n + 1)/4 for listed data, rn/4 for grouped data.
- Next in `secondary-6/`: the retyped Entrance papers `15363`–`15372` and `15378`–`15384` (sittings 2541–2546), then `15385`–`15406` (พ.ศ. 2520–2541).

### 2026-12-30 — Entrance คณิตศาสตร์ 1 and 2, ต.ค. 2545 and มี.ค. 2546

- Four papers are green, 144 of 144 items, level `ม.6`: `entrance15363_math` (Math 1, sat 12 มี.ค. 2546), `entrance15378_math` (Math 2, 11 มี.ค. 2546), `entrance15364_math` (Math 1, 11 ต.ค. 2545) and `entrance15379_math` (Math 2, 10 ต.ค. 2545), all from the retyped PhetCH edition. Items 1–8 are fill-in; part 2 is printed 1–28 again with four options, and is counted on here as 9–36.
- **No key**: every answer rests on its solver and separate check; the record of each item says so.
- `19937`, `19966` and `19963` are scans of the originals of `15363`, `15364` and `15379`. They print no key and are marked ignored, but the transcripts were compared with them. No scan of `15378` was found. `19965` is a scan of Math 1 sat 13 มี.ค. 2545, probably the original of `15365`, still "new".
- Paper problems: Math 2 มี.ค. 2546/3 has two solutions, 4 and √17 − 3; the whole number is recorded. Math 2 มี.ค. 2546/33 asks which c makes Σ|xᵢ − c| least, and every c from 9 to 12 does, so all four options are right; the median, 10.5 (option 4), is recorded. Math 1 ต.ค. 2545/28 prints x → a⁻¹ for x → a⁻ in the original; the retyped copy corrects it.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Readings, also on the item: quartile place r(n + 1)/4 for listed data, rn/4 for grouped data; variances divide by n; Math 2 ต.ค. 2545/32 takes every road as equally likely.
- Next in `secondary-6/`: the retyped Entrance papers `15365`–`15372` and `15380`–`15384` (sittings 2541–มี.ค. 2545), then `15385`–`15406` (พ.ศ. 2520–2541).

### 2026-12-30 — Entrance คณิตศาสตร์ 1 and 2, ต.ค. 2544 and มี.ค. 2545

- Four papers are green, 144 of 144 items, level `ม.6`: `entrance15365_math` (Math 1, sat 13 มี.ค. 2545), `entrance15380_math` (Math 2, 12 มี.ค. 2545), `entrance15366_math` (Math 1, 12 ต.ค. 2544) and `entrance15381_math` (Math 2, 11 ต.ค. 2544), all from the retyped PhetCH edition. Items 1–8 are fill-in; part 2 is printed 1–28 again with four options, and is counted on here as 9–36.
- **No key**: every answer rests on its solver and separate check; the record of each item says so.
- `19965`, `19972` and `19957` are scans of the originals of `15365`, `15366` and `15381`. They print no key and are marked ignored, but the transcripts were compared with them. No scan of `15380` was found.
- Two items have no right option as printed. Math 1 มี.ค. 2545/15 asks for the domain of f ∘ g, which gives 180; the answer, 30 (option 4), takes the domain of f. Math 2 มี.ค. 2545/32 asks for no two roses side by side, a chance of 1/5; the answer, 4/5 (option 1), is the chance that the three are not all together.
- Other paper problems: Math 1 มี.ค. 2545/27 gives three products that no equilateral triangle has, so ข is judged by the identity it tests; Math 2 มี.ค. 2545/29 needs x, y > 0, or xy² has no greatest value; Math 2 มี.ค. 2545/35 says 30 students where the table has 40; Math 2 ต.ค. 2544/34 gives room 1 a sum of squares too small for its mean, and only the pooled figures are used.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Readings, also on the item: grouped quartiles use rn/4; variances divide by n; Math 1 ต.ค. 2544/35 does not predict X from an equation made for Y.
- Next in `secondary-6/`: the retyped Entrance papers `15367`–`15372` and `15382`–`15384` (sittings 2541–มี.ค. 2544), then `15385`–`15406` (พ.ศ. 2520–2541). By their cover pages the remaining scans are `19958` (Math 1, 13 มี.ค. 2544), `19973` (Math 1, 12 ต.ค. 2543), `19967` (Math 2, 10 ต.ค. 2543) and `19949` (Math 1, 13 มี.ค. 2543).

### 2026-12-30 — Entrance คณิตศาสตร์ 1 and 2, ต.ค. 2543 and มี.ค. 2544

- Four papers are green, 144 of 144 items, level `ม.6`: `entrance15367_math` (Math 1, sat 13 มี.ค. 2544), `entrance15382_math` (Math 2, 12 มี.ค. 2544), `entrance15368_math` (Math 1, 12 ต.ค. 2543) and `entrance15383_math` (Math 2, 10 ต.ค. 2543), all from the retyped PhetCH edition.
- Numbering: 1–8 are fill-in and part 2 is counted on as 9–36, except in `15368`, which prints its 28 option questions first (1–28) and the fill-in part second (29–36 here).
- **No key**: every answer rests on its solver and separate check; the record of each item says so.
- `19958`, `19973` and `19967` are scans of the originals of `15367`, `15368` and `15383`. They print no key and are marked ignored, but the transcripts were compared with them. No scan of `15382` was found.
- One misprint in the retyped copy matters: Math 2 ต.ค. 2543 part 2 no. 20 (item 28) has 3x⁻³ under the last bar where the original has 3x³. The transcript follows the original; with the retyped form no option is right.
- Readings, also on the item: Math 1 มี.ค. 2544/8 takes the median as the c that makes the sum of distances least, though any c from 7 to 9 does; Math 2 มี.ค. 2544/36 asks for the time at z = −1.5, although "ไม่น้อยกว่า" as printed keeps the slower runners.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: the retyped Entrance papers `15369`–`15372` and `15384` (sittings 2541–มี.ค. 2543), then `15385`–`15406` (พ.ศ. 2520–2541). By its cover page the remaining scan `19949` is Math 1, 13 มี.ค. 2543.

### 2026-12-30 — Entrance คณิตศาสตร์ 1, ต.ค. 2541 to มี.ค. 2543, and คณิตศาสตร์ 2, มี.ค. 2543

- Five papers are green, 171 of 171 items, level `ม.6`: `entrance15369_math` (Math 1, sat 13 มี.ค. 2543), `entrance15384_math` (Math 2, same day), `entrance15370_math` (Math 1, ต.ค. 2542), `entrance15371_math` (Math 1, มี.ค. 2542) and `entrance15372_math` (Math 1, ต.ค. 2541), all from the retyped PhetCH edition. These were the last retyped Entrance papers.
- Numbering: the Math 1 papers have 34 items, fill-in 1–6 and then printed 1–24 and 25–28, counted on as 7–30 and 31–34. Math 2 has 35: 1–29 with options, then fill-in printed 1–6, counted on as 30–35.
- **Key**: `15370`, `15371` and `15372` print one on PDF page 17 (from mathcenter.net). It agrees with the solvers on 100 of 102 items. It is wrong on two of `15371`: item 9 (key 4, right 3) and item 31 (key 4, right 1); both records say why. `15369` and `15384` have no key.
- `19949` is a scan of the original of `15369`. It prints no key and is marked ignored, but the transcript was compared with it. No scan of the other four was found.
- No right option as printed: Math 2 มี.ค. 2543/14 adds the solutions on 0 ≤ x < 2π, which gives 5π; π/6 (option 1) fits 0 ≤ x < π/2 and is recorded.
- Reading, also on the item: Math 1 มี.ค. 2542/27 follows the key's 144, which tells the two mixed rooms apart; with rooms that are all alike it would be 72, also an option.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15385`–`15406` (Entrance, พ.ศ. 2520–2541).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2540 and 2541

- Two papers are green, 112 of 112 items, level `ม.6`: `entrance15385_math` (พ.ศ. 2541, 50 items, all with options) and `entrance15386_math` (พ.ศ. 2540, 62 items: 1–56 with options, then fill-in printed 1–6, counted on as 57–62). Both are the retyped PhetCH edition. Before ต.ค. 2541 there was one mathematics paper a year, คณิตศาสตร์ กข.
- **Key**: both print one on the last page (from mathcenter.net). It agrees with the solvers on all 50 items of 2541 and on 59 of 62 of 2540.
- The three others, each explained on its record: 2540/8 prints "west" where only "east" gives an option (option 2, as in the key); 2540/40 asks for an ellipse that is not among the options, and the key's option 1 has its axes the other way round; 2540/58 (part 3 no. 2) has the key 8, but the relation has 12 members, and 12 is recorded.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15387`–`15406` (Entrance, พ.ศ. 2520–2539).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2538 and 2539

- Two papers are green, 124 of 124 items, level `ม.6`: `entrance15387_math` (พ.ศ. 2539) and `entrance15388_math` (พ.ศ. 2538), 62 items each: 1–56 with options, then fill-in printed 1–6, counted on as 57–62. Both are the retyped PhetCH edition.
- **Key**: both print one on PDF page 31. It agrees with the solvers on 61 of 62 items of 2539 and on 60 of 62 of 2538.
- The three others, each explained on its record: 2539/29 has the key 25/16 where the ratio is 5/4; 2538/23 has the key 1 where the limit is 2; 2538/45 prints an integral from 0 that has no value, and the key's 2/3 is recorded.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- **Repaired**: the transcript parser takes every `(1)` at the start of a line as an option, so numbered statements in a stem were lost from the record (answers were not affected). In `15370`–`15372`, `15385` and `15386` (17 items) and in these two papers they are now written `ข้อความ 1: …`. Use that form when a stem numbers its statements.
- Next in `secondary-6/`: `15389`–`15406` (Entrance, พ.ศ. 2520–2537).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2536 and 2537

- Two papers are green, 94 of 94 items, level `ม.6`: `entrance15389_math` (พ.ศ. 2537) and `entrance15390_math` (พ.ศ. 2536), 47 items each: 1–41 with options, then fill-in printed 1–6, counted on as 42–47. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on 45 of 47 items in each paper.
- The four others, each explained on its record: 2537/27 and 2536/18 have two right options as printed (1 and 3; 1 and 2); 2537/33 asks for the greatest value of a function that has none, and the key's option is recorded; 2536/45 has the key 0.125 where the product is 0.25.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15391`–`15406` (Entrance, พ.ศ. 2520–2535).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2534 and 2535

- Two papers are green, 94 of 94 items, level `ม.6`: `entrance15391_math` (พ.ศ. 2535) and `entrance15392_math` (พ.ศ. 2534), 47 items each: 1–41 with options, then fill-in printed 1–6, counted on as 42–47. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on all 47 items of 2535 and on 46 of 47 in 2534.
- 2534/3: the key's 48 counts the subsets that meet B; as printed (S ∩ B = ∅) there are 16. 2535/41 follows the key's rule Σy = kΣx² (k = 1); least squares proper gives 104/99, which is not an option. Both are explained on their records.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15393`–`15406` (Entrance, พ.ศ. 2520–2533).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2532 and 2533

- Two papers are green, 94 of 94 items, level `ม.6`: `entrance15393_math` (พ.ศ. 2533) and `entrance15394_math` (พ.ศ. 2532), 47 items each: 1–41 with options, then fill-in printed 1–6, counted on as 42–47. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on all 47 items of 2532 and on 46 of 47 in 2533.
- 2533/7 has no wrong option as printed: the premise of option 3 can never hold. The key's option 3 is recorded, with the reason on its record.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15395`–`15406` (Entrance, พ.ศ. 2520–2531).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2530 and 2531

- Two papers are green, 94 of 94 items, level `ม.6`: `entrance15395_math` (พ.ศ. 2531) and `entrance15396_math` (พ.ศ. 2530), 47 items each: 1–41 with options, then fill-in printed 1–6, counted on as 42–47. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on 45 of 47 items in 2531 and 46 of 47 in 2530; the reasons are on the records.
- 2531/4: options 3 and 4 are both counterexamples (key: 4). 2531/34: the key's 2/15 is a share of all 300 smokers; of those asked about it is 8/13. 2530/22: the key's option 3 is true; option 2 is the wrong one.
- 2531/47 takes x below the mode (66.2; 113.8 would also fit). 2530/42 reads the 290 families without mangosteen as among the 790 growers.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15397`–`15406` (Entrance, พ.ศ. 2520–2529).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2528 and 2529

- Two papers are green, 100 of 100 items, level `ม.6`: `entrance15397_math` (พ.ศ. 2529) and `entrance15398_math` (พ.ศ. 2528), 50 items each, all with options. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on all 50 items of 2528 and on 46 of 50 in 2529; the reasons are on the records.
- 2529/31, 34 and 36: two options fit, and the key names one of them. 2529/45: the key has 1,200, the count is 3,600 (option 4).
- 2528/50: the printed X = 2 is a misprint for 3, the value that gives the printed line. The answer uses the printed line and is not affected.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15399`–`15406` (Entrance, พ.ศ. 2520–2527).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2526 and 2527

- Two papers are green, 100 of 100 items, level `ม.6`: `entrance15399_math` (พ.ศ. 2527) and `entrance15400_math` (พ.ศ. 2526), 50 items each, all with options. Both are the retyped PhetCH edition.
- **Key**: both print one on the last page. It agrees with the solvers on 49 of 50 items in each paper; the reasons are on the records.
- 2527/37: the term without x is the tenth (key: ninth). 2526/30: the root 0.50175… is 0.502 to three places (key: 0.501).
- Misprints in 2527 that do not change an answer: 8 (the point is not on the printed circle), 17 (the angles add to more than π/2), 42 (the median is 3799.50, printed 3799). 2527/31: the right option also leaves out x = 2/3.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- `sheetpipe convert` rewrites `otk/sheets/bank.json`: run it for one paper at a time. Two at once lost an item count in the 2528–2529 wave (found and repaired before the commit).
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15401`–`15406` (Entrance, พ.ศ. 2520–2525).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2524 and 2525

- Two papers are green, 98 of 98 items, level `ม.6`: `entrance15401_math` (พ.ศ. 2525, 48 items) and `entrance15402_math` (พ.ศ. 2524, 50 items). Both are the retyped PhetCH edition, now with five options (2525/6 prints four graphs).
- **Key**: both print one on the last page. It agrees with the solvers on all 48 items of 2525 and on 47 of 50 of 2524; the reasons are on the records.
- 2524/15: option 1 is the inverse of f ∘ g (key: none). 2524/40: ln x/x = ln 2/2 also holds at x = 4, so the key's option 5 fails; option 3 is recorded. 2524/42: option 1 is the only one with P(A ∪ B) = 1 (key: none; the stem's "ก็ต่อเมื่อ" can be read that way).
- 2524/43: the printed numbers contradict each other; the key's 1/15 is recorded. 2525/44: no data fit the printed means and deviations, so "none" is right. 2525/46: the variance 2.694 is 2.7 only when rounded.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15403`–`15406` (Entrance, พ.ศ. 2520–2523).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2522 and 2523

- Two papers are green, 98 of 98 items, level `ม.6`: `entrance15403_math` (พ.ศ. 2523, 50 items) and `entrance15404_math` (พ.ศ. 2522, 48 items). Both are the retyped PhetCH edition with five options.
- **Key**: both print one on the last page. The solvers differ from it on 2523/8 and /31 and on 2522/13, /21 and /29; the reasons are on the records.
- Two options fit in 2523/4 (1 and 3), 2522/2 (2 and 4) and 2522/28 (4 and 5); the key names one of each pair.
- 2522/41 asks for a wrong statement, but as printed all five are true; the solver says none, and the transcript keeps the key's option 4.
- 2523/16 is read as the whole distance at t = 3 (91, the key); the third second alone would be 69.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: `15405`–`15406` (Entrance, พ.ศ. 2520–2521).

### 2026-12-30 — Entrance คณิตศาสตร์ กข., พ.ศ. 2520 and 2521

- Two papers are green, 99 of 99 items, level `ม.6`: `entrance15405_math` (พ.ศ. 2521, 50 items) and `entrance15406_math` (พ.ศ. 2520, 49 items). Both are the retyped PhetCH edition with five options. This completes the yearly กข. series (`15387`–`15406`).
- **Key**: both print one on the last page. The solvers differ from it on 2521/40 (none; the key's "AB = 0 gives A = 0 or B = 0" is false) and 2520/41 (x − y = −2; key: none).
- 2520/3: option 3 carries a stray fraction copied from item 1, so as printed 3 and 5 are both impossible; the key's 5 is in the transcript. 2520/42: the sentence is true in all five sets; the key names the greatest.
- Every parsed stem and option was compared with the typed transcript; both papers match exactly.
- Knowledge: the same two scripts as above, all items mapped by hand; no new units or sets.
- Next in `secondary-6/`: the ASMOPSS ม.6 papers (`3545`–`3548`, `3568`, `3574`; `29884` and `29885` have the same sizes as `3574` and `3568`). The A-Level and วิชาสามัญ files still "new" there look like other editions of sittings already green; compare before digesting any.

### ASMOPSS ม.6, พ.ศ. 2567–2569 (`3545`, `3548`, `3568`; 75 questions, all green)

- National round, 25 answers to fill in; items 21–25 are in English. Set A (Thai) is digested. Set B of each year (`3546`, `3547`, `3574`) is the same paper in English, and `29885`/`29884` are second copies of the 2569 files; those five are `ignored`.
- **Key**: it agrees on all of 2569. The solvers differ from it on 2567/3, 6, 8, 10, 20, 21 and 2568/6, 9; sets A and B print those questions alike, and the reason is in each item's `note`.
- 2568/3: the functional equation contradicts itself; 753 follows from y = 1, the intended way.
- Knowledge: `sheet_digestion_asmopss_m6.py` (claims) and `sheet_digestion_asmopss_m6_sheets.py` (`sheet.json`); no new units or sets.
- Next in `secondary-6/`: the O-NET ม.6 scans and collections and the Entrance scans of 2547–2550 and 2558. The A-Level and วิชาสามัญ files still "new" there look like other editions of sittings already green; compare before digesting any. Otherwise go on to `upper-secondary/` and the lower levels.

### O-NET ม.6, ปีการศึกษา 2558 and 2561 (`939934`, `2944650`; 80 questions, both green)

- Two scans whose names hid the sitting: `939934-6-2558.pdf` was sat on 6 ก.พ. 2559 and `2944650-…-2562.pdf` on 2 มี.ค. 2562. `27093` is a second scan of the 2562 paper (`103073`) and is `ignored`.
- **Key**: the answer sheet at the end of the 2561 paper and the worksheets agree with all 40 solvers. 2558 prints none; the worksheets key items 6 and 29, which agree.
- 2558/19: with x, y ≥ 0 options 2 and 5 allow the same bags; option 2 states the two needs. 2558/39 takes the sample standard deviation.
- Knowledge: the existing O-NET scripts. The worksheet claims of มี.ค. 2562/26 (a mean) and /28 (a standard deviation) stood in each other's units and were swapped back.
- Also identified in `secondary-6/`: `9960`, `10175`, `10180` and `9592` are the เพชรยอดมงกุฎ ม.ปลาย contests of 2547–2550 (next), and `30662` and `29093` are the government scholarship papers of 2568 and 2569.

### เพชรยอดมงกุฎ ม.ปลาย, พ.ศ. 2547–2550 (`9960`, `10175`, `10180`, `9592`; 230 questions, all green)

- 2547 (ครั้งที่ 2) and 2548 have 60 answers to fill in, 2549 (ครั้งที่ 4; year from the file name) 20 four-option questions and 50 to fill in, 2550 (ครั้งที่ 5) 40 four-option questions. All are scans with a printed key.
- **Key**: the solvers differ from it on 2547/6, 33, 37, 45, 57, on 2548/10, 21, 25, 35, 40, 48, 55 (20 is blank), on 2549/24, 27, 32, 41, 45, 59 and on 2550/22; the reason is in each item's `note`. 2547/14 is misprinted (no limit as printed) and 2547/45 contradicts itself; the intended reading is used. So are 2548/45 (its domain excludes the answer) and 2549/48 (an exponent misprinted).
- Knowledge: `sheet_digestion_phetyod_m6.py` (claims) and `sheet_digestion_phetyod_m6_sheets.py` (`sheet.json`); no new units or sets.
- Next in `secondary-6/`: the scholarship papers `30662` and `29093`.

### Government scholarship ม.ปลาย, พ.ศ. 2568–2569 (`30662`, `29093`; 30 questions, all green)

- Written papers of five questions with three parts each; the parts are numbered 1–15. A part with sub-parts is one question whose answer lists them.
- **No key**: every answer rests on `solve` and an independent `check`. 2568/3 (part 1.3) is not determined as printed; the answer reads "พหุนามกำลังสอง" as a perfect square, and the item's `note` says so.
- Knowledge: `sheet_digestion_scholarship_m6.py` (claims) and `sheet_digestion_scholarship_m6_sheets.py` (`sheet.json`); no new units or sets.

### A-Level and วิชาสามัญ editions in `secondary-6/` (`23548`; 30 questions, green)

- `23548` sorts the Math 1 sittings of 2555–2567 by topic, and pages 186–205 add a separate 30-item paper headed only "Alevel". Only that paper is digested (`alevel23548_math`); the key agrees with the solvers on all 30.
- 36 other files are `ignored`, each with the bank number of the sitting it repeats: 33 publishers' editions, `4305727` (a mock paper picked from 2566–2569), and the Math 2 collections `23534` and `23547`. The วิชาสามัญ Math 2 paper of 2564 is the O-NET ม.6 paper of academic year 2563 (`onet20012_math`).
- The editions were matched by wording, item by item, and image-only files by page renders and keys. The publishers rebuild a sitting from memory, so order and wording differ; the 2567 Math 1 editions recall two questions differently from `19983`.
- `11448` is a contest for kindergarten to ป.6, filed under ม.6 by mistake; take it with the primary papers. Left in `secondary-6/` besides it: the OCR AS/A-Level papers with their mark schemes, and the 1,398-page collection `23519`.
- Knowledge: `sheet_digestion_alevel_gtr.py` (claims) and `sheet_digestion_alevel_gtr_sheets.py` (`sheet.json`); no new units or sets.

### Mathematical Association contests in books, `upper-secondary/` (`10089`, `9475`; 295 questions, green)

- `10089` is a scanned book of the association's upper-secondary contests of 2541–2545, each with worked solutions. All five years are one sheet, `samakhom10089_math`, newest year first: 2545 = 1–30, 2544 = 31–60, 2543 = 61–96, 2542 = 97–131, 2541 = 132–166. The tags carry the year and the number in that year.
- The book agrees with the solvers on all 166. Item 6 of 2541 contradicts itself (no matrix meets both conditions); its answer follows formally and is noted in the sheet.
- `9475` is the earlier book, 2538–2542. Only 2538–2540 are taken from it, as `samakhom9475_math`: 2538 = 1–47, 2539 = 48–94, 2540 = 95–129. Its 2541 and 2542 are the papers above.
- The book agrees with the solvers on all 129. Item 46 of 2539 has two answers, 165 and 229, and the book gives both; item 2 of 2539 prints 23 for 2 in a bound.
- 28 other Thai files in `upper-secondary/` are `ignored`, each with the bank number of the sitting it repeats (วิชาสามัญ 2555–2564, PAT 1 of 2559–2562, association contests of 2555, 2562 and 2566–2568).
- `23528` (exponentials and logarithms, 92 items) and `23529` (sets, 44 items) sort PAT 1 questions by topic and have no answers. Their sheets `pat1_23528_math` (8) and `pat1_23529_math` (4) hold only the items of sittings that are not in the bank as papers: the trial test of October 2551, and 2564 and 2565. Item 91 of `23528` is left out because it needs the fare of "company A" from an earlier question that the file does not give. Claims: `sheet_digestion_pat1_topics.py`.
- Knowledge: `sheet_digestion_samakhom_books.py` (claims) and `sheet_digestion_samakhom_books_sheets.py` (`sheet.json`); no new units or sets.

### Thailand Mathematics Contest (TMC) ม.5, `secondary-5/` (8 papers; 240 questions, all green)

- The contests of academic years 2553 (`tmc8058_math`), 2554 (`tmc8042_math`) and 2555 (`tmc8050_math`), 30 items each: 24 with five options and 6 fill-in. The file names carry the calendar year of the contest, one later than the academic year.
- Later contests: 2563 (`tmc7982_math`), 2564 (`tmc8002_math`), 2565 (`tmc7992_math`), 2566 (`tmc8012_math`) and 2568 (`tmc8032_math`).
- Only 2564 and 2568 print a key; elsewhere every answer rests on the solver and its independent check. The solvers disagree with the key on three items: 5 and 20 of 2564 and 9 of 2568 (reasons in the sheet notes).
- No option is right in item 24 of 2563 (15 polynomials) and item 5 of 2564 ({0}).
- Three items of 2554 need a reading, given in the sheet notes: item 5 (the zero vector is perpendicular to every vector), item 24 (`a` and `b` from all ten digits) and item 30 (cubes that differ after turning: 230). The data of item 22 of 2555 cannot occur with whole numbers.
- Knowledge: `sheet_digestion_tmc_m5.py` (claims) and `sheet_digestion_tmc_m5_sheets.py` (`sheet.json`); one new unit, `math.entrance.degree-sum-parity`, with no problem set yet.

### Thailand Mathematics Contest (TMC) ม.4, `secondary-4/` (8 papers; 240 questions, all green)

- The contests of academic years 2553 (`tmc8057_math`), 2554 (`tmc8041_math`) and 2555 (`tmc8049_math`), 30 items each: 24 with five options and 6 fill-in.
- Later contests: 2563 (`tmc7981_math`), 2564 (`tmc8001_math`), 2565 (`tmc7991_math`), 2566 (`tmc8011_math`) and 2568 (`tmc8031_math`).
- Only 2564 and 2568 print a key; elsewhere every answer rests on the solver and its independent check. The solvers disagree with the key on items 3 and 7 of 2568 (reasons in the sheet notes).
- Items that need a reading have a note in the sheet; among them: item 29 of 2553 (no point of the ellipse has the stated ratio, but the perimeter is the same for every point) and item 8 of 2554 (empty relations count as functions).
- Knowledge: `sheet_digestion_tmc_m4.py` (claims) and `sheet_digestion_tmc_m4_sheets.py` (`sheet.json`).

### Thailand Mathematics Contest (TMC) ม.3, `secondary-3/` (8 papers; 240 questions, all green)

- The contests of academic years 2553–2555 (`tmc8056_math`, `tmc8040_math`, `tmc8048_math`), 2563–2566 (`tmc7980_math`, `tmc8000_math`, `tmc7990_math`, `tmc8010_math`) and 2568 (`tmc8030_math`), 30 items each: 24 with five options and 6 fill-in.
- Only 2564 and 2568 have a key. It is wrong for items 8 and 20 of 2564 and items 23 and 25 of 2568, and item 19 of 2568 has four right options as printed; the sheet notes give the reasons. In the other papers every answer rests on the solver and its independent check.
- Item 14 of 2563 has no right option as printed.
- Six items of 2553 are flawed as printed; the sheet notes say how each is answered. Items 2, 12 and 21 have two right options, item 17 has none (32 printed for 16), item 27 has a gcd condition that does not fit the simplest root, and the conditions of item 30 contradict each other.
- Knowledge: `sheet_digestion_tmc_m3.py` (claims and three new units: the pigeonhole principle, the subtraction game, powers of two as measures) and `sheet_digestion_tmc_m3_sheets.py` (`sheet.json`).

### Thailand Mathematics Contest (TMC) ม.2, `secondary-2/` (8 papers; 240 questions, all green)

- The contests of academic years 2553–2555 (`tmc8055_math`, `tmc8039_math`, `tmc8047_math`), 2563–2566 (`tmc7979_math`, `tmc7999_math`, `tmc7989_math`, `tmc8009_math`) and 2568 (`tmc8029_math`), 30 items each: 24 with five options and 6 fill-in.
- Only 2564 and 2568 have a key. It is wrong for item 4 of 2564 and items 4, 19 and 29 of 2568; the sheet notes give the reasons. In the other papers every answer rests on the solver and its independent check.
- Flawed items of 2553: two options of item 6 say the same, item 18 has no right option, item 23 needs a fourth term that is not given, and the conditions of item 30 contradict each other. The sheet notes say how each is answered.
- Knowledge: `sheet_digestion_tmc_m2.py` (claims) and `sheet_digestion_tmc_m2_sheets.py` (`sheet.json`).

### Thailand Mathematics Contest (TMC) ม.1, `secondary-1/` (8 papers; 240 questions, all green)

- The contests of academic years 2553–2555 (`tmc8054_math`, `tmc8038_math`, `tmc8046_math`), 2563–2566 (`tmc7978_math`, `tmc7998_math`, `tmc7988_math`, `tmc8008_math`) and 2568 (`tmc8028_math`), 30 items each: 24 with five options and 6 fill-in.
- Only 2564 and 2568 have a key. It is wrong for item 8 of 2564. In the other papers every answer rests on the solver and its independent check.
- Two right options: item 24 of 2564 (the key gives one of them) and item 21 of 2566.
- Flawed items of 2553: item 9 has no right option (3 : 7 is printed the other way round), item 12 has two, and the conditions of item 30 contradict each other. The sheet notes say how each is answered.
- Knowledge: `sheet_digestion_tmc_m1.py` (claims) and `sheet_digestion_tmc_m1_sheets.py` (`sheet.json`).

### O-NET ม.3, `secondary-3/` (12 papers; 290 questions, all green)

- The papers of school years 2558 (`onet928428_math`) and 2559 (`onet103109_math`), 30 items each, and 2560 (`onet103091_math`) and 2562 (`onet27072_math`), 25 items each: four options, and 5 to 7 fill-in items at the end. All are scans, transcribed by hand.
- Then the papers of 2561 (`onet2944899_math`) and 2563 (`onet27076_math`), 25 items each, and 2564 (`onet2944950_math`) and 2565 (`onet27082_math`), 20 items each.
- Then the papers of 2566 (`onet13143_math`), 2567 (`onet7726_math`) and 2568 (`onet7730_math`), 20 items each, and the mathematics part of the joint Thai and mathematics paper of 2552 (`onet26752_math`, pages 31–45, 30 items). Its Thai part (50 items) is left to the Thai series.
- Not digested: `27080` (2564) is a cut-off file without a usable page, and `2944950` is the paper of that year; `23549` is a collection of the papers of 2560–2566 sorted by indicator; `23550` is a retyped copy of the paper of 2566 (`13143`).
- All papers except those of 2552 and 2558 have a filled-in answer sheet, and it agrees with every solver. Those two have no answers, so theirs rest on the solver and its independent check.
- Views of solids are read from the drawings into cube heights; the transcripts describe each drawing in words.
- Knowledge: `sheet_digestion_onet_m3.py` (claims) and `sheet_digestion_onet_m3_sheets.py` (`sheet.json`).

### O-NET ป.6, `primary-6/` (11 papers; 195 questions, all green)

- The papers of school years 2558 (`onet928372_math`), 2559 (`onet103102_math`), 2560 (`onet103087_math`), 2561 (`onet103077_math`) and 2562 (`onet103064_math`), 20 items each: 15 or 16 with four options, the rest fill-in. All are scans, transcribed by hand.
- Then the papers of 2563 (`onet3910_math`, 20 items; the file name says 2564, the year it was sat) and 2564 (`onet3906_math`), 2565 (`onet13103_math`), 2566 (`onet3902_math`), 2567 (`onet3898_math`) and 2568 (`onet3895_math`), 15 items each: 11 with four options and 4 fill-in.
- Not digested: `27052` is the same scan as `103064`; `27056` is a broken copy of the paper of 2563 (`3910`) with blank pages.
- All papers except that of 2558 have a filled-in answer sheet, and it agrees with every solver. The paper of 2558 has no answers, so its answers rest on the solver and its independent check.
- Nets, wheels and grids are read from the drawings; the transcripts describe each drawing in words.
- Knowledge: `sheet_digestion_onet_p6.py` (claims) and `sheet_digestion_onet_p6_sheets.py` (`sheet.json`).

### TEDET ม.3, `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2607_math`), 2558 (`tedet2605_math`), 2559 (`tedet2603_math`) and 2560 (`tedet9889_math`), 30 items each: fill-in with whole numbers of at most three digits, and from 2559 on some items with five options. Transcribed by hand from the page images.
- Then 2561 (`tedet9914_math`), 2562 (`tedet10823_math`, the All Thailand Evaluation Test), a second round of 2562 (`tedet2597_math`, the All Star Intelligent Contest), 2563 (`tedet9716_math`) and 2564 (`tedet10723_math`), 30 items each.
- Then 2565 (`tedet10088_math`), 2566 (`tedet9515_math`), 2567 (`tedet10571_math`), 2568 (`tedet2583_math`) and 2569 (`tedet2581_math`), 30 items each. This completes the ม.3 papers of 2557-2569.
- No paper prints its answers, so the answers rest on the solver and its independent check. Eight items whose wording leaves room are read as the notes in `sheet.json` say (2557/28, 2559/5, 2559/14, 2561/8, 2564/18, 2569/20, 2569/23 and 2569/27); the lengths of 2566/14 make a flat triangle, which its note says.
- `2638`, `2640`, `2654`, `2660`, `2662` and `2664` carry `.3` in the file name but are papers of ป.3.
- Knowledge: `sheet_digestion_tedet_m3.py` (claims) and `sheet_digestion_tedet_m3_sheets.py` (`sheet.json`).

### TEDET ม.2, `secondary-2/` and `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2579_math`), 2558 (`tedet2577_math`), 2559 (`tedet2575_math`), 2560 (`tedet11009_math`), 2561 (`tedet9445_math`), 2562 (`tedet2571_math` for the All Star round and `tedet10824_math`), 2563 (`tedet11098_math`), 2564 (`tedet10639_math`), 2565 (`tedet9948_math`), 2566 (`tedet10385_math`), 2567 (`tedet9756_math`), 2568 (`tedet2557_math`) and 2569 (`tedet2555_math`), 30 items each: fill-in with whole numbers of at most three digits, and from 2558 on some items with five options. Transcribed by hand from the page images.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2559/21, 2560/9 and 2560/23; All Star 2562/10, 19 and 29; 2563/4 and 24; 2565/12; 2566/20; 2567/3 and 25; 2568/12).
- `2609` to `2636` in `secondary-3/` carry `.2` in the file name; `2636` is a paper of ป.2, so check the others before digesting them.
- Knowledge: `sheet_digestion_tedet_m2.py` (claims) and `sheet_digestion_tedet_m2_sheets.py` (`sheet.json`).

### TEDET ม.1, `secondary-1/` and `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2553_math`), 2558 (`tedet2551_math`), 2559 (`tedet2549_math`), 2560 (`tedet11230_math`), 2561 (`tedet10778_math`), 2562 (`tedet2543_math` for the All Star round and `tedet11325_math`), 2563 (`tedet10692_math`), 2564 (`tedet10827_math`), 2565 (`tedet9804_math`), 2566 (`tedet10699_math`), 2567 (`tedet11364_math`), 2568 (`tedet2529_math`) and 2569 (`tedet2527_math`), 30 items each: fill-in with whole numbers of at most three digits, and from 2559 on some items with five options. Transcribed by hand from the page images.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/16, 2559/16 and 18, 2560/29, All Star 2562/21, 2562/18, 2563/23, 2565/26, 2566/27, 2567/22, 2568/8, 17 and 25).
- Knowledge: `sheet_digestion_tedet_m1.py` (claims) and `sheet_digestion_tedet_m1_sheets.py` (`sheet.json`).

### TEDET ป.2, `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2636_math`), 2558 (`tedet2634_math`), 2559 (`tedet2632_math`), 2560 (`tedet2630_math`), 2561 (`tedet2628_math`), 2562 (`tedet2626_math` for the All Star round and `tedet2623_math`), 2563 (`tedet2621_math`), 2564 (`tedet2619_math`), 2565 (`tedet2617_math`), 2566 (`tedet2615_math`), 2567 (`tedet2613_math`), 2568 (`tedet2611_math`) and 2569 (`tedet2609_math`), 30 items each: fill-in with whole numbers of at most three digits, and some items with five options (four in 2558/10). Transcribed by hand from the page images. The bank keeps them in the folder `secondary-3/`, although they are for primary 2.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/28, 2559/13 and 29, 2561/9, All Star 2562/19 and 30, 2562/4, 2563/29, 2567/12 and 23, 2568/5 and 30).
- Knowledge: `sheet_digestion_tedet_p2.py` (claims) and `sheet_digestion_tedet_p2_sheets.py` (`sheet.json`).

### TEDET ป.3, `secondary-3/` (12 papers; 360 questions, all green)

- The papers of 2557 (`tedet2664_math`), 2558 (`tedet2662_math`), 2559 (`tedet2660_math`), 2560 (`tedet10629_math`), 2561 (`tedet11368_math`), the All Thailand and All Star rounds of 2562 (`tedet10801_math`, `tedet2654_math`), 2563 (`tedet10954_math`), 2564 (`tedet10129_math`), 2565 (`tedet11119_math`), 2568 (`tedet2640_math`) and 2569 (`tedet2638_math`), 30 items each: fill-in with whole numbers of at most three digits, and some items with five options.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/26, 2559/19, 25 and 29, 2560/12 and 29, 2561/7 and 17, All Thailand 2562/21, All Star 2562/24, 2563/28, 2564/29, 2565/21, 2568/17, 2569/3 and 22).
- Knowledge: `sheet_digestion_tedet_p3.py` (claims) and `sheet_digestion_tedet_p3_sheets.py` (`sheet.json`).

### TEDET ป.4, `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2691_math`), 2558 (`tedet2689_math`), 2559 (`tedet2687_math`), 2560 (`tedet10422_math`), 2561 (`tedet10254_math`), the All Thailand and All Star rounds of 2562 (`tedet9510_math`, `tedet2681_math`), 2563 (`tedet9951_math`), 2564 (`tedet10397_math`), 2565 (`tedet10652_math`), 2566 (`tedet10253_math`), 2567 (`tedet11021_math`), 2568 (`tedet2668_math`) and 2569 (`tedet2666_math`), 30 items each: fill-in with whole numbers of at most three digits, and some items with five options.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/29, 2558/12 and 17, 2559/14 and 27, 2560/5 and 14, 2561/16, 22, 25 and 29, All Thailand 2562/30, All Star 2562/12, 15 and 26, 2563/12 and 28, 2564/29, 2565/6 and 17, 2566/20 and 22, 2567/7 and 13, 2568/26, 2569/10).
- Knowledge: `sheet_digestion_tedet_p4.py` (claims) and `sheet_digestion_tedet_p4_sheets.py` (`sheet.json`).

### TEDET ป.5, `secondary-3/` (14 papers; 420 questions, all green)

- The papers of 2557 (`tedet2719_math`), 2558 (`tedet2717_math`), 2559 (`tedet2715_math`), the All Star round of 2562 (`tedet2709_math`), 2568 (`tedet2695_math`), 2569 (`tedet2693_math`), 2560 (`tedet9609_math`), 2561 (`tedet11105_math`), the All Thailand round of 2562 (`tedet11091_math`), 2563 (`tedet10983_math`), 2564 (`tedet11166_math`), 2565 (`tedet9976_math`), 2566 (`tedet10770_math`) and 2567 (`tedet9494_math`), 30 items each: fill-in with whole numbers of at most three digits, and some items with five options.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/26 and 29, 2558/17, 2559/14 and 26, All Star 2562/27 and 29, 2568/17, 19 and 30, 2560/10 and 21, 2561/26, All Thailand 2562/29 and 30, 2563/24 and 27, 2565/6 and 28, 2566/3, 2567/4 and 28).
- Knowledge: `sheet_digestion_tedet_p5.py` (claims) and `sheet_digestion_tedet_p5_sheets.py` (`sheet.json`).

### TEDET ป.6, `secondary-3/` (14 papers; 419 questions, all green)

- The papers of 2557 (`tedet22087_math`), 2558 (`tedet22088_math`), 2559 (`tedet22089_math`), the All Star round of 2562 (`tedet2737_math`), 2568 (`tedet22098_math`), 2569 (`tedet2721_math`), 2560 (`tedet10545_math`), 2561 (`tedet9875_math`), the All Thailand round of 2562 (`tedet9548_math`), 2563 (`tedet9868_math`), 2564 (`tedet9404_math`), 2565 (`tedet10039_math`), 2566 (`tedet9738_math`) and 2567 (`tedet11202_math`), 30 items each except 2557, whose item 30 the committee withdrew (the paper prints only a note): fill-in with whole numbers of at most three digits, and some items with five options.
- No paper prints its answers, so the answers rest on the solver and its independent check. Items whose wording or figure leaves room are read as the notes in `sheet.json` say (2557/14 and 20, 2559/15 and 30, All Star 2562/5, 18, 20, 22 and 24, 2568/28, 2560/4, 15 and 24, 2561/5, 12 and 23, All Thailand 2562/5 and 26, 2563/19 and 30, 2565/16, 2566/18, 2567/22).
- Knowledge: `sheet_digestion_tedet_p6.py` (claims) and `sheet_digestion_tedet_p6_sheets.py` (`sheet.json`).
