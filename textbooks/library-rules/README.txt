CFCS library files, packaged 14 Dec 2026. Copy this folder into textbooks/ and keep it as
its own folder, so nothing overwrites the newer repo scripts.

How exact is each file?
  character_progression_v2.json  Byte-exact copy of the original library master.
  validate.py                    Written out again by Claude from the library text. Tested:
                                 0 errors, 0 warnings on all four pre-R3 books.
  build_backmatter.py            The library version, rebuilt from the repo copy plus the library's
                                 validator import. Tested: regenerating leaves all four
                                 pre-R3 books unchanged. (Already removed from the library.)
  CFCS_QA_Oracle_v1_3.md         Written out again by Claude from the library text.
  Content_Schema_v2_1.md         Not byte-checked. The library originals are still in the
  S_Tier_Policy.md               Project if you want to compare wording.
  Rebuild_Workflow_v4.md

Not included: 00_CFCS_MEMORY_SEED.md (stays in the Project; keep it out of a public repo).
