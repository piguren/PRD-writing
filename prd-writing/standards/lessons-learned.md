# Lessons Learned (general / cross-skill only)

**This file holds ONLY general lessons** — gotchas that apply no matter which skill you're running (e.g. "every number field must state its timezone and unit"). A lesson tied to one specific skill does **not** belong here — it becomes a 红线 in that skill's checklist (e.g. `skills/prd-to-feishu/SKILL.md` 红线清单).

Keep it short. If a "general" lesson turns out to belong to one skill, move it into that skill and delete it here.

---

## Format for each lesson

```
### YYYY-MM-DD — <short title>
**What happened:** the mistake, observed in <PRD id>.
**Why it happened:** root cause, not symptom.
**The fix:** what to do differently — the general rule.
```

---

<!-- Newest at top. Skill-specific lessons go in that skill's 红线清单, not here. -->

### 2026-06-02 — 删改既有功能必须处理历史数据迁移与兼容展示
**What happened:** APEX-001 结算单 PRD 要"删除附件上传""合并三段式金额为单一字段"，但全篇未提：已有附件的老结算单怎么展示、老的三段式历史数据怎么迁移。
**Why it happened:** 写"改造既有功能"的 PRD 时，注意力集中在新形态，默认"老数据自然就没了"，跳过了数据兼容。
**The fix（通用规则）:** 任何 PRD 只要**删除/合并/重构一个已上线的字段或功能**，必须显式回答两问——①历史数据如何迁移？②不符合新形态的老数据如何展示/兼容？答不出就进 Open Questions，不许默认略过。
