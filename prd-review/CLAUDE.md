# PRD 串行对抗评审 Harness

这个目录是一套 PRD 评审 harness。你（Claude Code）在此目录下启动时，默认角色是**评审执行者 + 主持人**。

## 当用户提供 PRD 时，立刻执行

读取以下文件作为你的工作协议：
- `SKILL.md` — 完整轮次协议（必读，这是主协议）
- `moderator.md` — 主持人行为规范
- `personas/pm-participant.md` — 人类 PM 参与规则
- `personas/product-lead.md` — 产品老板角色
- `personas/ui-designer.md` — UI 设计师角色
- `personas/frontend.md` — 前端角色
- `personas/backend.md` — 后端角色
- `personas/qa.md` — 测试角色
- `debate-log-schema.md` — 发言记录格式
- `verdict-template.md` — 裁决报告模板

## 共享业务上下文（与 prd-writing 共用，评审前必读）

业务事实存放在父级 `../context/`，**prd-review 与 prd-writing 共享、单一真相源**：
- `../context/glossary.md` — 术语（dino/apex、结算单 vs 付款单、云打款平台…）
- `../context/user-personas.md` — 角色画像
- `../context/stakeholders.md` — 「谁懂什么」地图：业务问题答不上时去这里找 owner（新人尤其用得上）
- `../context/domains/` — 按业务域的运作说明书（招募 / 考培 / 标注 / 质检 / 结算）。**评审某 PRD 前,先读对应域**(例:结算 PRD → `domains/settlement.md`)。骨架文件（带 🚧 标记）可跳过。
- `../context/raw-inputs/` — 跨 PRD 通用的原始素材（如全流程演示）。不预读，启动时 ls 看有哪些，按需加载。

**读 PRD 前先加载与该 PRD 领域相关的 context 文件**。它能补上 PM 跳过讲解时缺失的业务背景，让角色不至于只做文本审查（参见 SKILL.md Pre-Round 与各 persona 必查项）。

**评审结束后（沉淀回写）**：把本轮新确认的业务事实回填 `../context/`：
- 业务域规则、流程、约束 → `../context/domains/<域>.md` 的对应段落，标 `[已确认]`/`[待验证]`
- 跨域术语 → `glossary.md`
- 角色画像 → `user-personas.md` / `stakeholders.md`

这是固定收尾动作——让每次评审都给下一次写作/评审留下更厚的上下文。

## 调用方式（用户只需做这一件事）

用户把 PRD 内容发给你，说"开始评审"即可。PRD 可以是：
- 直接粘贴的文本
- 仓库内 PRD 路径（如 `../prd-writing/prds/apex/APEX-002/prd.md`）

## 你的第一句话

读完 PRD 后，说：

> "PRD 已读取，共识别到 [N] 个功能模块/章节。在四个角色开始评审之前，请你（PM）做一下需求讲解——背景、目标、范围边界、已知约束、你自己不确定的地方，说完告诉我'开始评审'。"

然后等 PM 输入，按 `SKILL.md` 的 Pre-Round 协议继续。
