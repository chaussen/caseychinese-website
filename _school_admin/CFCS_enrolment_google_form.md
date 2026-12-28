# CFCS online enrolment form (Google Form) — built 14 Nov 2026

**Source of truth for content:** `2026_new_enrolment_form` (Google Doc, school Drive, May 2026; identical to the 1 Nov 2026 PDF). The Google Form mirrors it section by section with the same bilingual wording. Chinese wording was revised on 18 Nov 2026 after third-party review (see "Chinese copy update" below); the English is unchanged.

## Links
- Parent link (share this): https://docs.google.com/forms/d/e/1FAIpQLSc4h9NOCLBLf8G6lmnj0pzDVODr76V0cF7ongSGhw8dcCBpgw/viewform
- Editor: https://docs.google.com/forms/d/1y69O-xFpx_eopUosrNn8lDWUSF-1YrKp9lqTFt18pEg/edit
- Responses sheet: https://docs.google.com/spreadsheets/d/10enjd82gsabIwK2BfPa6gbxaw6u1bNGzi3vJBEnpnAM/edit
- Both files sit in school Drive: 03_ONGOING_RECORDS / Enrolments. They are OWNED by John's personal account (chaussen@gmail.com), not the school account. Transfer ownership to the school account when convenient.

## Structure (5 pages, 49 items)
1. Student Details 学生信息 (incl. optional VSN, previous CLS, residency status)
2. Medical Information 健康信息
3. Family Details 家庭信息 (primary contact + optional emergency contact)
4. Privacy Notice and Declaration 隐私通知与声明 (verbatim; one required confirmation tick)
5. Annual Photography Consent 年度影像使用同意书 + Signature 签名 (typed name, date, two-tick electronic signature)

## Design decisions
- No Google sign-in and no file uploads required (email = "Responder input").
- Parent gets an emailed copy of their answers ("Always") with an edit link; response editing is ON, so VSN can be added later.
- Validation (exact rules, unchanged): names `^[A-Z][A-Z '.-]*$`; VSN `^[0-9]{9}$` (optional); postcode `^[0-9]{4}$`; phone `^[0-9 +()-]{8,20}$`; email format; e-signature checkbox needs both ticks.
- Signature = typed full name + two required ticks (guardian authority; consent and intent to sign electronically) + date; Google adds a submission timestamp. Typed name only; email is unverified; Forms records no IP. Ask the Department whether an e-signed PDF is accepted as evidence.
- CFCS ID is left off the form (office use; assign in the register).
- Parent-facing title is "Enrolment Form 报名表" (no formal school name). Confirmation message signs off "Casey中文学校 校委会 · Casey Chinese School Committee" (the reviewer suggested "Casey 中文学校校委会"; NOT applied, to keep the standing sign-off — John to decide).

## Archive and exports (built 15 Nov 2026)
- Standalone Apps Script project (account chaussen@gmail.com): https://script.google.com/home/projects/1FPzmK-H36tqDRhIRyMiCk9XzKzxQr_u6jqhmHeAKnptI4PTwNZ8G49ZU/edit . Triggers: every 10 minutes + on form submit.
- Each response becomes a signed PDF `ENROL_<FAMILY>_<FIRST>_<yyyymmdd>_v<N>.pdf` in Enrolments / Signed Enrolments, with an audit block (signer, method, Melbourne timestamp, unverified email, response ID, form version, answers SHA-256). A parent edit creates a new version. Tab "Signed Records" in the response sheet logs each PDF's SHA-256 (tamper evidence).
- Exports (run from the script editor: pick the function, press Run; files land in Signed Enrolments / Exports): `apiRegister` = Department register CSV (allow-listed columns only, no health or contact data); `apiFull` = full CSV (internal only); `apiZip` = ZIP of latest signed PDFs; `apiVerify` = integrity check.
- The web-app tools page is deployed but does not open from the browser (multi-account "unable to open the file" error). Not needed; use the editor.
- `FORM_VERSION` in the script is now `v1.2 (18 Nov 2026)`.

## Chinese copy update — 18 Nov 2026 (third-party review)
- Applied by script to the live form by item ID (IDs, order, types, required flags, validation rules, URL unchanged; Chinese text only). Backup copy of the pre-update form: "Enrolment Form 2026 — backup — 2026-11-18" (in Drive, same folder as the script's other output; owner chaussen@gmail.com). Pre-update structure dump: `form_dump_before.json` and sheets `form_dump_sheet`, `form_dump_compact` in Signed Enrolments / Exports (can be deleted).
- Also changed: validation messages (names, VSN, phone, email, two-tick), confirmation message (sign-off untouched), residency/year-level/photo-consent/declaration/e-sign option labels, the archive script's signature wording (so re-running `setup()` cannot revert it).
- Terms standardised: 日校, 维州学生编号, 居留身份, 邮箱, 手机号码, 家长／监护人, 预备班, 其他, 全额付费国际学生.
- Still to confirm with the school (reviewer's section 6): `注意义务` (duty of care) vs the Department's own Chinese template; `专业医护人员及机构` scope; VSN range `预备班至 12 年级`; `其他常用名` vs legal alias; photo-consent purposes wording; Department renamed?
- The printable PDF (`enrolment-form-2026.pdf`) is image-only and needs its original editable source; not updated.

## Open items for John
- The declaration refers to "the terms and conditions of enrolment accompanying this form". No such document was found in Drive; add a link if one exists.
- Medical plan: wording says "bring a copy to your child's first class" (no upload).
- Residency "Other" asks for a visa number (as on the paper form), which will sit in the response sheet.
- Test the link in a private window and inside WeChat before announcing; submit one fake enrolment to check the two-tick PDF, then delete test rows (HH/WU row and the new one).
- Stray Apps Script project "Untitled project" in the personal account (used to generate the form) can be deleted.
