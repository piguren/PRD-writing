# PRD Template

This is the required structure for every PRD. Copy the block below into a new file at `prds/<product>/<PRD-ID>/prd.md`. Keep section headings exactly as written — `scripts/check-completeness.py` matches on them.

Path convention: see `standards/naming-conventions.md` (PRD is a **folder**, `prd.md` is inside).

---

```markdown
---
title: <Feature name>
prd_id: <see naming-conventions.md>
product: dino | apex
status: draft | in-review | approved | shipped | deprecated
author: <name>
created: YYYY-MM-DD
updated: YYYY-MM-DD
---

# <Feature name>

## 1. Problem

What user problem are we solving? State it as a problem, not a solution.
- **Who has it:** link to persona(s) in `../context/user-personas.md`
- **Evidence:** data, tickets, interviews — not "we think"
- **Cost of not solving it:** what happens if we ship nothing

## 2. Goals & non-goals

**Goals** (what success looks like, each measurable):
- ...

**Non-goals** (explicitly out of scope — as important as goals):
- ...

## 3. Solution overview

The shape of the solution in 3–5 sentences. A reader should grasp the approach before any detail.

## 4. Requirements

Each requirement has an ID (see naming-conventions.md), a persona it serves, and a priority.

| ID | Requirement | Persona | Priority (P0/P1/P2) |
|---|---|---|---|
| REQ-... | ... | ... | P0 |

## 5. Data model & fields

Every field obeys `standards/data-field-standard.md`. Validated by `scripts/check-data-fields.py`.

| Field name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| ... | ... | yes/no | ... | ... |

## 6. User flows / interaction

Key flows, including the unhappy paths. Edge cases live here, not in the engineers' heads.

## 7. Scope boundaries

- **In scope for v1:** ...
- **Out of scope (and why):** ...
- **Deferred to later:** ...

## 8. Open questions

Unresolved product decisions. Each: the question, who must decide, and the deadline.

| Question | Owner | Needed by |
|---|---|---|
| ... | ... | ... |

## 9. Success metrics

How we'll know it worked after launch. Tie back to the Goals.

## 10. Dependencies & risks

What this needs from other teams; what could go wrong.
```

---

## Notes on using the template

- **Don't delete sections to "keep it short."** If a section is N/A, write "N/A — [one-line reason]". Empty-looking PRDs hide thinking gaps.
- The **Problem** section is the one that decides whether the PRD is any good. If you can't fill it with evidence, you're not ready to write the rest.
- **Open questions are a feature, not a weakness.** A PRD with honest open questions beats one with confident wrong assumptions.
