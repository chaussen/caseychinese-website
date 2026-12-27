# Book 1 Final Illustrated Render (`v7.4`) — Full Audit & Visual QC Report

**Date:** 2026-12-27 (AEDT)  
**Input Content:** `content_b1.json` (v7.4 — SHA-256 `0bc14eb5ecee54ccf88d9c2067cab55636d81cbc82810c2c716403964bb009a1`, exact match verified)  
**Base Bundle Archive:** `book1_render_bundle.zip` (`44,861,072` B, MD5 `005de7c2a004c4d218d8157625a4d64`, exact match verified)  
**Renderer:** `render_design_v7_4_patched.py` (**unmodified** — all 5 newly approved PNGs matched existing `manifest.json` filenames 1-to-1; zero `.diff` required)  
**WeasyPrint:** `70.0` (rendered with `--from-plan` after all 5 new PNGs were integrated)

---

## 1. PDF Output Metrics & Reassembly

| Metric | Value |
|---|---|
| Output Filename | `book1_v7_4_illustrated.pdf` |
| Total Pages | **157 pages** |
| Page Breakdown | Front matter: 7 · U1: 16 · U2: 17 · U3: 18 · U4: 18 · U5: 18 · U6: 17 · U7: 17 · U8: 19 (plus appendix/back matter through p. 157) |
| Exact File Size | **`58,049,020` bytes** (~55.36 MiB) |
| MD5 Checksum | `d417f2fccf8a1cacc22135b89b9f5998` |
| SHA-256 Checksum | `b5f3e455beb51138d52bc677848026cb8bd87a42d6019f92b3dc239e011659f9` |
| Chunks (`pdf_parts/`) | **12 chunks** (`book1_v7_4_illustrated.part_00`..`part_11`: 11 × `5,242,880` B + `377,340` B = `58,049,020` B) |

**Reassembly command (byte & checksum verified):**
```bash
cat book1_v7_4_illustrated.part_* > book1_v7_4_illustrated.pdf
md5sum book1_v7_4_illustrated.pdf
# Expected: d417f2fccf8a1cacc22135b89b9f5998
sha256sum book1_v7_4_illustrated.pdf
# Expected: b5f3e455beb51138d52bc677848026cb8bd87a42d6019f92b3dc239e011659f9
```

---

## 2. Pre-Render Material Audit Summary

### `content_b1.json` (v7.4) Integrity
- **SHA-256:** `0bc14eb5ecee54ccf88d9c2067cab55636d81cbc82810c2c716403964bb009a1` (**PASS** — exact match)
- **W-chars:** **`83`** total (`59` core W-chars in `characters_core.cards` + `24` extension W-chars in `extension.cards`) — **PASS**
- **Recognise row chars:** `64` (`8` × `8` units) — **PASS**
- **Raw `**` markdown:** **`0`** — **PASS**
- **Raw `【...】` brackets:** **`0`** — **PASS**
- **VCAA prose leaks:** **`0`** (`8` hits are exclusively structured schema field `"vcaa_codes": ["VC2LC2E01"...]`, one per unit) — **PASS**
- **`trace`/`grid` mismatches:** **`0`** — **PASS**

### Image Manifest & Bundle Audit
- **Total `manifest.json` entries:** `146` (`142` live + `4` run-4 dropped IDs: `b1_avatar_wenwen`, `b1_u05_ex02_icon_cat`, `b1_u05_ex02_icon_puppy`, `b1_u05_ex02_icon_fish`)
- **Base `book1_render_bundle.zip` PNGs:** `114`
- **Additional QA-approved Drive assets staged into `book1/images/`:**
  - 4 single-frame replacements: `b1_cover.png` (from `b1_cover.jpg`), `b1_avatar_xh_mama.png` (from `b1_avatar_xh_mama_v2.jpg`), `b1_fm_tone1_ma_mum.png` (from `b1_fm_tone1_ma_mum_v2.jpeg`), `b1_u02_ext_reading.png` (from `b1_u02_ext_reading_v2.jpg`)
  - 16 cropped card PNGs from `cards_u01_u04.jpg` (8) and `cards_u06b.jpg` (8, plus copy `b1_u06_ex08_kele_cola.png`)
  - 6 cropped strip PNGs from `wide9_01.jpg` (2), `wide9_02.jpg` (2), `wide9_03.jpg` (2)
  - **5 brand-new approved PNGs** from `Final_Approved_For_Textbook_QA/`: `b1_u02_ex06_xiaohong_family.png`, `b1_u04_ex04_body.png`, `b1_u08_ex02_map.png`, `b1_u08_ex02_photos.png`, `b1_u08_ex07_sequence.png`
- **Total PNGs in `book1/images/` at render time:** **`142`** (`142` of `142` live manifest IDs — **0 missing live images**)
- **Renderer placement summary:** **`136 of 142`** IDs placed (`193` total placements, `142` with a PNG; `6` U6 loanword cards remain unplaced in renderer)

### Automated Layout & Typography Checks
- **Kaiti scan:** `14,226` Chinese runs in Kai (`806` quoted inside English wrapped in Kai); `956` in headings/labels (`23` kinds); **`0` outside both** (**PASS**)
- **Doubled brackets (`（（` / `））`):** **`0`** (**PASS**)
- **Stranded headings (< 20 mm below):** **`none`** (**PASS**)
- **Lines/images past bottom margin:** **`none`** (**PASS**)
- **Lines wider than their box (> 1 mm):** **`none`** (**PASS**)
- **Text lines over a picture:** **`0`** (**PASS**)
- **Inline answer boxes:** `56` checked, **`0` drawn over preceding text** (**PASS**)
- **Character cards:** tallest `82.0 mm` (limit `82 mm`), **`0` over limit** (**PASS**)
- **Ruby words:** `8,550` words; pinyin condensed in `3,956`; space added at `995` boundaries; widest word space `0.97 mm` (**`0` over `1.5 mm` cap**) (**PASS**)

---

## 3. Visual QC Verdicts (120-dpi PNG Previews)

| Check / Asset | Exact PDF Page(s) | Verdict | Notes |
|---|---|---|---|
| **Cover** (`b1_cover.png`) | `p. 1` | **PASS** | Crisp cinnabar-red frame, arch window cleanly frames Mingming, `启蒙` + `凯西中文学校` razor sharp, zero tofu. |
| **NEW: `b1_u02_ex06_xiaohong_family.png`** | **`p. 33`** (U2 Q10) | **PASS** | Crisp ink-and-wash family portrait right beside options (1)–(4); clean aspect ratio, zero cropping or overlap. |
| **NEW: `b1_u04_ex04_body.png`** | **`p. 68`** (U4 Q7) | **PASS** | Clean child body-parts illustration right beside items (1)–(5); crisp margins, zero clipping or overlap. |
| **NEW: `b1_u08_ex02_photos.png`** | **`p. 137`** (U8 Q2) | **PASS** | Full-width 4-photo New Year strip (`171.0 × 76.0 mm`); crisp, balanced margins, zero overlap. |
| **NEW: `b1_u08_ex02_map.png`** | **`p. 138`** (U8 Q2) | **PASS** | World map with Melbourne inset and red dots cleanly beside `Běijīng / Box Hill / Mò'ěrběn / Xīnjiāpō` chips. |
| **NEW: `b1_u08_ex07_sequence.png`** | **`p. 140`** (U8 Q11) | **PASS** | Full-width 5-panel chronological sequence strip (`171.0 × 76.0 mm`) aligned cleanly above the 5 dashed option cards. |
| **`B1R-001`** (`box3` → `box1` closing box) | `p. 20` (U1), `p. 144` (U8) | **PASS** | Exactly **1** inline 田字格 square box on `这一课里，我最喜欢的一个字是 [☐]。`. |
| **`B1R-002`** (`《静夜思》` pinyin above Hanzi) | `p. 26` | **PASS** | All 4 lines render pinyin cleanly **above** Hanzi. |
| **`B1R-003`** (`带回家` sun icon spacing) | `p. 74` (U4), `p. 144` (U8) | **PASS** | Clean white margin between sun SVG icon and numerals `1`–`5`. Zero collision. |
| **`B1R-004`** (`core_sentences` opener box) | `p. 8` (U1) | **PASS** | Rounded `核心句型 · Key Sentences` 2×2 card sits cleanly below unit title band with ruby pinyin, English gloss, and pattern notes. |
| **`B1R-005`** (`U1 Q17` centering & spacing) | `p. 19` | **PASS** | `我叫＿＿。` centered horizontally at bottom of card frame; `xiě shàng  Wǒ jiào` spaced cleanly. |
| **`《咏鹅》`** (`把音拖长一点`) | `p. 79` | **PASS** | Both follow-along prompts show `把音拖长一点`, pinyin cleanly above Hanzi. |

---

## 4. Remaining Honest Caveats & Open Items

1. **`Andika` font absent in sandbox:** `/usr/share/fonts/truetype/andika/` is not installed here, so pinyin rendered with `DejaVu Sans` fallback. Install `Andika-Regular.ttf` / `Andika-Bold.ttf` locally for final print lock.
2. **`pypinyin` absent in sandbox:** Runtime GB/T 16159 deterministic syllable-splitting shim (`shims/align_shim.py`) injected in memory without modifying `pinyin_align.py` or `render_design.py`. 6 long culture/prompt strings containing English words or `\u200b` triggered the `B1R-002` fallback (safely placing `<p class="pyl">` **above** Hanzi). Install real `pypinyin` locally for print lock.
3. **3 missing stroke-order characters (`strokes/stroke-data.json`):** `warning: no stroke data for 福蓝黄 - Kai glyph drawn in the cell` — `福` (U8 core, **HIGH**), `蓝` (U3 ext, MEDIUM), `黄` (U3 ext, MEDIUM).
4. **6 U6 loanword cards unplaced by renderer:** PNGs (`b1_u06_card_pisa_pizza`, `b1_u06_card_kafei_coffee`, `b1_u06_card_qiaokeli_chocolate`, `b1_u06_card_kele_cola`, `b1_u06_card_sanmingzhi_sandwich`, `b1_u06_card_hanbaobao_hamburger`) were cropped from `cards_u06b.jpg` and **ARE present** in `book1/images/`, but the renderer reports them as `unplaced` (due to v7.4 U6b structure changes).
5. **`b1_u02_ext_reading_v2.jpg` bottom corners:** Confirmed visually — contains **2 drop-shadowed patch boxes** near the bottom (left of the boy, and beneath grandma's feet) plus 2 faint red chop-seal stamps at the extreme bottom corners. Clean these before final print lock.
6. **`b1_u01` culture text (`Mr Smith / Ms Wang`):** `content_b1.json` currently keeps English `Mr Smith` (3 hits) and `Ms Wang` (11 hits) in both Chinese/pinyin/English culture lines (`史密斯先生` / `王女士`: 0 hits). Pending editorial sign-off (`B1D-001`).

---

## 5. Exact Local-Repo Sync Checklist

Download into your local repository (do **not** overwrite older archive folders in Drive):

1. **PDF (`textbooks/design/book1/book1_v7_4_illustrated.pdf`):**
   - Download all 12 chunks from `pdf_parts/`: `book1_v7_4_illustrated.part_00` .. `book1_v7_4_illustrated.part_11`
   - Concatenate & verify:
     ```bash
     cat book1_v7_4_illustrated.part_* > book1_v7_4_illustrated.pdf
     sha256sum book1_v7_4_illustrated.pdf
     # Expect: b5f3e455beb51138d52bc677848026cb8bd87a42d6019f92b3dc239e011659f9
     ```
2. **5 New Approved Illustrations (`textbooks/design/book1/images/`):**
   - `b1_u02_ex06_xiaohong_family.png`
   - `b1_u04_ex04_body.png`
   - `b1_u08_ex02_map.png`
   - `b1_u08_ex02_photos.png`
   - `b1_u08_ex07_sequence.png`
3. **Metadata & QC Report (`textbooks/design/book1/`):**
   - `manifest.json`
   - `FINAL_RENDER_V7_4_ILLUSTRATED_QC_REPORT.md`
4. **Already synced / unchanged:**
   - `content_b1.json` (v7.4, SHA-256 `0bc14eb5...`)
   - `render_design_v7_4_patched.py` (unmodified)
5. **Optional `git` command:**
   ```bash
   git add textbooks/design/book1/images/b1_u02_ex06_xiaohong_family.png \
           textbooks/design/book1/images/b1_u04_ex04_body.png \
           textbooks/design/book1/images/b1_u08_ex02_map.png \
           textbooks/design/book1/images/b1_u08_ex02_photos.png \
           textbooks/design/book1/images/b1_u08_ex07_sequence.png \
           textbooks/design/book1/FINAL_RENDER_V7_4_ILLUSTRATED_QC_REPORT.md \
           textbooks/design/book1/manifest.json
   git commit -m "feat(book1): integrate 5 final approved illustrations & v7.4 illustrated render QC"
   git push
   ```
   *(Keep large binary PDF out of git if your repo uses Drive/LFS; track `manifest.json` + PNGs + QC report.)*
