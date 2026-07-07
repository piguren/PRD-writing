---
title: 结算单中国场景重构（创建/列表/详情）
prd_id: APEX-001
product: apex
status: draft
author: 应畅
created: 2026-05-29
updated: 2026-06-02
---

# 结算单中国场景重构（创建/列表/详情）

## 1. Problem

APEX 结算单当前与海外版本完全一致，字段与流程为海外结算逻辑设计，不适配中国场景。
- **Who has it:** 项目经理（创建并提交结算单的人）。persona 已锚定于共享 `prd-writer/context/user-personas.md`「项目经理」。
- **Evidence:** 三段式「待结算→结算调整→应结算」是海外口径，中国项目经理实际只需直填一个金额；单张 30 人结算单逐条编辑约 10 分钟；创建页强制走数据来源导入/附件上传两个中国场景永远跳过的步骤；列表页看不到创建人，归责链路长。
- **Cost of not solving it:** 每张单重复耗时、误填概率高、敏感金额操作无法追溯创建人。

## 2. Goals & non-goals

**Goals:**
- 项目经理可即开即填，独立完成一张单下所有人金额录入并提交财务。
- ⚠️ 待补充可度量目标：单张录入耗时由 ~10 分钟降至 < ___ 分钟（基线/目标需确认）。

**Non-goals:**
- 不改动财务侧审核流程（本期仅项目经理侧三页）。
- 不改动海外版本结算逻辑。

## 3. Solution overview

对创建页、列表页、详情页三页做最小改造：创建页删除数据来源导入与附件上传；列表页新增创建人；详情页将三段式金额合并为单一「结算金额」并改为列表内直接编辑 + 批量编辑 + 保存。

## 4. Requirements

| ID | Requirement | Persona | Priority |
|---|---|---|---|
| REQ-001 | 创建页删除「数据来源导入」与「附件上传」及相关逻辑 | 项目经理 | P0 |
| REQ-002 | 列表页新增「创建人」列，展示创建人姓名 | 其他管理员 | P0 |
| REQ-003 | 详情页将待结算/结算调整/应结算合并为单一「结算金额」 | 项目经理 | P0 |
| REQ-004 | 「结算金额」列在创建人 + 未提交/已驳回状态下为可直接编辑输入框，其余只读 | 项目经理 | P0 |
| REQ-005 | 详情页提供多选 + 批量编辑（统一设置金额）+ 保存按钮 | 项目经理 | P1 |
| REQ-006 | 有未保存修改时，切页/返回/提交均二次确认 | 项目经理 | P0 |

## 5. Data model & fields

⚠️ 原 PRD 未定义任何字段类型，以下为按 data-field-standard 推导的草案，待确认。

| Field name | Type | Required | Description | Constraints |
|---|---|---|---|---|
| id | uuid | yes | 结算单主键 | — |
| title | string | yes | 结算单标题，如 202605-结算单 | — |
| status | enum | yes | 结算单状态 | one of: draft, submitted, rejected, approved |
| created_by | uuid | yes | 创建人（项目经理）FK to user | — |
| created_at | timestamp | yes | 创建时间 UTC | — |
| amount | decimal | yes | 合并后的单人结算金额 | >= 0 |
| currency | string | yes | 币种 ISO 4217 | length 3 |

## 6. User flows / interaction

Happy path：创建（无导入/无附件）→ 详情页逐人或批量填「结算金额」→ 保存 → 提交财务。
Unhappy path（已定义）：有未保存修改时切 tab/返回/提交 → 二次确认弹窗。
⚠️ 待补充：列表/详情的 Loading / Empty / Load-Failed 状态；删除附件后老数据的展示；批量编辑「统一金额」的真实场景确认。

## 7. Scope boundaries

- **In scope for v1:** 创建/列表/详情三页的上述 6 条改造。
- **Out of scope:** 财务审核流程、海外版本逻辑。
- **Deferred:** 历史结算单的三段式字段迁移策略（需单独确认）。

## 8. Open questions

| Question | Owner | Needed by |
|---|---|---|
| 录入耗时的量化目标与基线？ | 应畅 | 评审前 |
| 结算单完整状态机？已提交后财务通过/驳回如何流转？ | 应畅 + 财务 | 评审前 |
| 批量编辑「统一金额」的真实使用场景？是否应为按比例/批量公式？ | 应畅 | 评审前 |
| 金额币种是写死 ¥ 还是多币种字段？精度？ | 应畅 | 评审前 |
| 老的三段式金额历史数据如何迁移/展示？ | 应畅 | 评审前 |
| 删除附件后，已带附件的老结算单如何展示？ | 应畅 | 评审前 |

## 9. Success metrics

⚠️ 待量化：单张结算单录入耗时下降幅度；金额误填率下降。

## 10. Dependencies & risks

依赖：用户表（创建人 FK）。风险：合并金额字段涉及历史数据迁移；批量统一金额若语义不符实际场景将返工。
