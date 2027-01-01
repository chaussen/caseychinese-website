---
name: cfcs-textbook-work
description: Use when auditing, editing, rendering or handing off the CFCS textbooks (textbooks/content_b*.json, the book PDFs, or another agent's review of them).
---

# CFCS textbook work

`AGENTS.md` governs. This adds only what it does not say. John's newest words win over both.

## Before you start

- Find the newest textbook commit (`git log --all -3 --date=iso -- textbooks`). `main` can be far behind. One task per book edits content.
- Read `textbooks/STUDENT_PAGE_RULES.md`, then John's newest rows in `CFCS_John_Observations.md`, including which books are paused.

## Order of work

Audit everything in scope, make one list, settle the options, lock one plan, render once. No fix-and-render loop.
For quick feedback between rounds use `design/preview.py`. Run the full layout only when John approves or asks.

## Decide or ask

The agents settle design and detail between themselves. John rules on real disputes, merges and signatures. Don't ask him about counts.

## Before saying it is fixed

- Moving, adding or splitting an exercise? Move every number that points at it (see the last line of `STUDENT_PAGE_RULES.md`). A check of the number set alone does not see a reorder.
- Run `python3 check_all.py`. NOT RUN and OPEN are not passes. Installing a missing module needs John's yes.
- Read the changed JSON field. If a page was rendered, look at that page too. Say which of the two you did.

## Review

- Nobody signs off their own work. A fresh reader does the exercises with answers hidden and gets none of our earlier verdicts.
- No task, helper or agent runs on Opus or Fable unless John asks for it by name (1 Jan 2027). A helper started from a Claude Duet session can be moved to a larger model than it asks for, so for a fresh reader use a new Gemini chat or a task John has set up.

## Handing to another agent

- Follow the team rules (latest `CFCS_TEAM_RULES` in Drive, section 8): a file in HANDOFFS and one line for John.
- Write it as a discussion: where we are, what we are unsure of, what do you see that we don't. Invite disagreement. Don't dictate the fix.
- End with a short prompt John can copy.
