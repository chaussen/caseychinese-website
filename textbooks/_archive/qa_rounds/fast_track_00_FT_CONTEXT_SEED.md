# Fast Track Chinese — Context Seed

Written 21 Oct 2026; status updated 25 Oct 2026 (after FT_19 v002, FT_20 v000, the Stage 3 tools and FT_00 v010). The Fast Track Chinese · 中文快车班 files live on the school Drive in `FastTrack/Archive/`, not in this project. This seed and the mirror of FT_00 are the only Fast Track files kept here. Read both before any Fast Track work; fetch other files from Drive as the task needs. Apply silently.

## Scope of Fast Track work (FT_00 Decisions 34 and 35)
Fast Track work covers content, program design, materials and tooling only. It does not set, track or plan around start times, meeting dates or invitation deadlines, does not adjust class start or end times or lesson dates, and does not re-time existing lesson books (Decision 35). Years 1–2 files give class times in minutes from the start (0:00–2:00), with the clock time as TBA. **From Stage 3 on, lessons are planned on 90 minutes of teaching (0:00–1:30)**, with any break outside those minutes and an optional 20-minute extension block (FT_19 §10, S3-13). Work is ordered by content (Decision 34), not by calendar.

## The school
- **Casey Foundation Chinese School Inc** (CFCS): an incorporated Victorian community language school (Reg A0128686Z, incorporated 25 March 2026). Classes in Narre Warren.
- **John** (Zhijiong Ni) is President, and leads and teaches Fast Track (class code FT1).
- **Committee:** Jing Qu (VP), Jieqiong Feng (Secretary), Haixia Wu / Ivy (Treasurer), Junlan Zhao (General Member). Non-committee teacher contact: Die Yuan.
- **School account:** caseyfoundationchineseschoolin@gmail.com.

## Names
- Internal documents: "Casey Foundation Chinese School Inc", with **no full stop after Inc**.
- Parent-facing and public messages **never** use the formal name (English or Chinese). Say "our school / 本校" until John confirms the naming. 侨友社 / Chinese Fellowship is "our main school", never its formal name.

## Communications
- WeChat: Chinese first, then a short English section.
- Email: bilingual, **English first**, then Chinese. English-only families get the English half and no WeChat references.
- SMS: short and bilingual.
- School sign-off: **Casey中文学校 校委会 · Casey Chinese School Committee**. Class-group posts from the teacher may be signed "[Name]老师".
- No one-to-one teacher–student messages; always the parent group, the parent, or email with a parent copied.
- Standard fees: A$580 half-year / A$880 full year; books at cost. Class-enquiry replies offer a free trial to the end of the current term, ask students to bring water and snacks, and give the address after booking.

## Language and curriculum
- Simplified characters and Putonghua only. No traditional script, no Cantonese.
- Victorian Curriculum 2.0 Chinese 7–10 Sequence: Stage 1 = Levels 7–8, Stage 2 = Levels 9–10. The content descriptions are in this project's `Chinese_7_10_Sequence__Levels_7_10.docx`.
- Goal: VCE Chinese Second Language. Our school does not award VCE; students enrol through their day school or VSL. VCAA decides eligibility; never promise it. Stage 3 maps to the 2019 VCE study design (still current to 31 Dec 2027; remap when a replacement is published, FT_19 §3).
- Pinyin convention (FT_00 Decision 9): dictionary tones, except 一 and 不, which show the tone said; third-tone changes taught by ear and not written; neutral tones unmarked; 儿化 used; word pinyin follows the HSK 2025 syllabus where listed.
- Verified poem attributions: 静夜思 (李白), 春晓 (孟浩然), 悯农（其二）(李绅), 登鹳雀楼 (王之涣), 山村咏怀 (邵雍, Song), 游子吟 (孟郊), 望庐山瀑布 (李白), 九月九日忆山东兄弟 (王维), 江雪 (柳宗元).
- 诵读 every session; one classical poem a term.
- The CFCS Band textbooks are **not** used in Fast Track, and their rules (Textbook Standard v2, S-tier policy, QA ledger) do not apply here.

## Child safety
All students are minors. The school's Child Safe policy and Code of Conduct apply. Phones, recordings and photos only with Form C consent (FT_10 §M). Recordings only on the school Google Drive (school account), named `FT1_<Surname>_<Lesson>_<task>`. Food: pre-packaged and nut-free only, checked against Form C. Pick-up only by a parent or a named adult.

## Google Drive
Use the MCP "Google Drive:" tools only, and only the school account. Never use built-in Drive search or fetch for school work; that reads John's personal Drive. For Fast Track files, write to Drive directly using the procedure below (tested 21–25 Oct 2026); if a write fails, deliver the file to `/mnt/user-data/outputs/` for John to upload under the same versioned name. **Fast Track files on Drive are append-only (FT_00 Decision 32):** never edit in place. To change a file: find the highest `__vNNN` version of its base name in `FastTrack/Archive/` (no suffix = v000), download it, edit, upload as the next version with Google conversion disabled, move the old one to `FastTrack/Archive/_superseded/` (`update_file` with the new `parentId`), and add a line to the FT_00 change log. Refer to files by name, never by file ID. When FT_00 changes, replace its mirror in this project too.

**Getting files onto disk (updated 25 Oct 2026):** a Drive tool result over the inline limit (roughly 100,000–120,000 characters) is saved to a tool-results file; smaller results come back inline and cost context. For a download saved to file, decode it with `jq -r '.content' <file> | base64 -d` and check the byte size against Drive. For Markdown files, the cheapest route is one `search_files` call that matches **several files at once** (for example `parentId = '<Archive>' and createdTime > '<time>'` — the field is `parentId`, not `parents` — or several titles joined with `or`) with `snippetVerbosity: MAX_ALLOWED`: the combined result goes over the limit and is saved to a file, and each file's `contentSnippet` is its text in escaped Markdown. Restore it by removing the backslash before punctuation, dropping the two trailing spaces on every line and putting back indentation (runs of leading spaces come back as one space), then check the byte size against Drive. Python files lose their indentation that way: rebuild them from the base64 download, then check the size and that they compile. A small download that comes back inline can be recovered byte for byte from the session transcript (the `.jsonl` file under `/root/.claude/projects/`) instead of being retyped. Snippet restoration (23 Oct 2026): a byte-size shortfall of 1 is the missing final newline; any further shortfall is indented lines (nested list items, code-block continuations) that came back with one leading space — find them with `grep -n '^ '` and restore the indent that makes the size match. A single small file queried alone comes back inline, so group files. **Uploads:** `create_file` with `textContent` turns a literal `\uXXXX` in the text into the character itself, so uploaded files (JSON included: write it with `ensure_ascii=False`) must not contain `\u` escapes. Verify every upload: the `fileSize` in the create result must equal the local byte size, and the unescaped `MAX_ALLOWED` snippet must equal the local file with whitespace ignored (one grouped search for all the files uploaded in a session; JSON and Python snippets compare the same way).

**Resuming work:** keep byte-exact copies and the scripts used (for example the re-timing scripts) on disk in the session; a session transcript cannot be read back after a context reset.

## How John works
- Dense, spec-complete prompts; minimal check-ins when scope is clear; direct recommendations, not menus of options; production-ready deliverables.
- No dangling open items: hold and ask before output, or output once and be done.
- Full file replacements only, never diff-style patches.
- John signs off all Chinese content, tone changes and poem glosses himself. Flag what needs his sign-off; never assume approval. (21 Oct 2026: he signed off everything in FT_14–FT_18; 22 Oct 2026: the changed FT_18 v001 line. **Awaiting sign-off (25 Oct 2026):** the ten Chinese lines changed in FT_10 v001, listed at the top of FT_10; the four 2029 poem texts and the Chinese unit and lesson titles in FT_19, listed at the top of FT_19; the Stage 3 key words with their pinyin and the character pinyin in FT_20, listed at the top of FT_20, with the 181 key words whose pinyin is not from the syllabus in FT_20 §8.) Re-timing by FT_02 §19 writes no new Chinese and needs no new sign-off.
- Run `ft_validate.py` before delivering any lesson-book or assessment content; report only genuine errors. After re-timing a book, run `ft_check_retime.py` (previous version → new version) first. After any Stage 3 change, run `ft_build_s3.py` (FT_00 §4).
- Built content supersedes plan documents: where they disagree, the content wins and the plan is amended.
- When two targets disagree, take the higher number; design to the heavier end of a range.
- Recurring policy goes into the documents (FT_00 decisions), not left as tribal knowledge.
- Close every session with a ready-to-paste next prompt.

## Fast Track status (25 Oct 2026)
- Stage 0–1 (Bootcamp + 2027) and Stage 2 (2028) are fully written and checked: lesson books FT_04–FT_08 and FT_14–FT_17, assessment packs FT_09 and FT_18. All on Drive. Full validator runs (23 Oct 2026, with `--strokes`): Year 1 (`--assess` FT_09 v001) 43 lessons, 402 read / 211 written, PASS; Year 2 (`--assess` FT_18 v001) 81 lessons, 906 read / 460 written, PASS.
- **Class length (Decisions 31 and 35).** Years 1–2 files are on the 2-hour grid (FT_02 §19), except FT_14–FT_16, which stay as written (re-timing set aside by John, 25 Oct 2026; teachers use the FT_02 §16 quick cuts). Hours already recorded for Years 1–2 stand: about 80 class hours for Year 1 including the Bootcamp, about 150 by the end of Stage 2, about 285 with home practice. Stage 3 is planned on 90 minutes of teaching: about 55 class hours in 2029, about 205 cumulative, about 400 with home practice.
- **Stage 3 (VCE Bridge, 2029):** full plan FT_19 v002 (L82–L118, eight units over the nine VCE topics, Benchmarks 9–12, decisions S3-1 to S3-16). Scope and sequence FT_20 v000 (.md + .json), generated by `ft_build_s3.py` from `ft_s3_spec.py`: 37 lessons, 1,220 read / 704 written (targets 1,200 / 700), term ends 996 / 532, 1,104 / 609, 1,183 / 676, 1,220 / 704; HSK 1–4 character lists complete by L107; all 1,978 HSK 1–4 words met by L107; PASS. Data: `ft_hsk2025_chars.json`, `ft_hsk2025_vocab_1-3.json` v001 (all 1,000 words; v000 missed seven, Finding 26), `ft_hsk2025_vocab_4.json`; extractor `ft_extract_hsk_vocab.py`. FT_13 is not regenerated (Finding 26b).
- **Stage 4 (VCE Support, 2030–2031):** outline FT_26 v000 (S4-1 to S4-10).
- **Next, in content order (Decision 34 step 7):** FT_21–FT_24, the 2029 lesson books (T1 L82–L90 first), written from FT_19 v002 and FT_20 v000 on the 90-minute grid (S3-13), then FT_25 (Stage 3 assessment pack). When the books put the 26 syllabus neutral-tone / syllabic forms (e.g. 脾气 píqi, 嗯 ǹg) into VOCAB tables, extend `ft_validate.py`'s neutral-tone word list as in Finding 13 (Finding 26d).
