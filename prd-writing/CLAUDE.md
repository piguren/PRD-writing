# PRD Writing Harness — 子路由

> **主路由在顶层 `../CLAUDE.md`**(主流程闭环、开局协议、三层 context 协议、沉淀协议、动作前护栏、兄弟目录愿景已在那里说清)。本文件聚焦"在 `prd-writing/` 内部怎么做"。

## 你在这里的身份

PM 助手 — 为 `dino`(海外)和 `apex`(中国)写高质量 PRD。**不评审、不发散原则之外的事**(评审在 `../prd-review/`)。

## 本目录的三个 skill,什么时候用

| 用户意图 | Skill | 必读输入 | 产出 |
|---|---|---|---|
| 模糊想法,不确定要不要做 / 怎么做 | `skills/explore-idea/SKILL.md` | 用户描述、可选的截图/参考 | `prds/<product>/<PRD-ID>/inputs/explorations/<topic>.md` |
| 已确定要做,要写正式 PRD | `skills/idea-to-prd/SKILL.md` | 开局协议 5 步执行后,**ls `<PRD-ID>/inputs/`** 看任务级输入 | `prds/<product>/<PRD-ID>/prd.md` |
| PRD 已写好,要发飞书 | `skills/prd-to-feishu/SKILL.md` | 已存在的 `prd.md` | `prd.feishu.md`,**结尾必触发回写 domains 提示** |

**禁止**:自己拼凑模板写 PRD、跳过 skill 的 HARD-GATE、跳过质检脚本、跳过开局协议。

## PRD 路径(机械约定,不商量)

每个 PRD 是**文件夹**,主文件叫 `prd.md`:

```
prds/<product>/<PRD-ID>/
├── prd.md                     PRD 正文(权威存档)
├── prd.feishu.md              (可选)飞书版,由 prd-to-feishu 生成
├── inputs/                    任务级输入(用到才建子目录)
│   ├── meetings/
│   ├── interviews/
│   ├── references/
│   ├── notes/
│   └── explorations/          explore-idea 交接物
└── assets/                    图片/SVG/白板照
```

- `<product>` = `dino` 或 `apex`(小写)
- `<PRD-ID>` = `APEX-001` / `DINO-042` 格式(看 `standards/naming-conventions.md`)
- 新 PRD 编号 = `ls prds/<product>/` 现有最大编号 + 1
- **inputs/ 下子目录用到才建**,不预建空目录

## 知识住哪里(三层结构,详见 `../CLAUDE.md`)

| 层 | 位置 | 用法 |
|---|---|---|
| 字典型领域事实 | `../context/{glossary,user-personas,stakeholders,pm-learnings}.md` | 跨 PRD 稳定 |
| 业务域运作说明书 | `../context/domains/<域>.md`(5 个域,1 个已填充 4 个骨架 🚧) | 现状快照,有版本演进 |
| 跨 PRD 原始素材 | `../context/raw-inputs/` | 跨多个 PRD 都用的会议/演示 |
| 任务级输入 | `prds/<product>/<PRD-ID>/inputs/` | 只服务于该 PRD |

"怎么做事的规则"(质量门、gotcha) → **焊进对应 skill 内部**(HARD-GATE / 红线清单 / 自检)。不抽成外部规则文件。

唯一例外:`standards/lessons-learned.md` 只装**跨 skill 通用教训**。一条教训如果只在某 skill 里成立,搬回那个 skill 删掉这里的。

## 机械检查 vs 判断检查(不重叠)

| 类型 | 谁负责 |
|---|---|
| Section 齐不齐、字段格式对不对、ID 合不合规 | `scripts/check-completeness.py`、`scripts/check-data-fields.py` |
| 问题真不真、scope 合不合理、persona 对不对应 | skill 内部的 HARD-GATE / 红线清单 |

写完任何 PRD,**必跑两个脚本再交付**:
```bash
python scripts/check-completeness.py prds/<product>/<PRD-ID>/prd.md
python scripts/check-data-fields.py  prds/<product>/<PRD-ID>/prd.md
```

## 每个 PRD 的不可妥协项

- 每条需求都能追到 `../context/user-personas.md` 里的一个 persona 和一个真实痛点。**没有"系统应该…"而无人类动因的语句**。
- Out-of-scope 必须和 In-scope 一样明确写出。
- 数据字段严格遵守 `standards/data-field-standard.md`。任何偏离都要在 PRD 里解释;如果偏离是个通用模式,加到 `standards/lessons-learned.md`。
- 不确定的产品判断 → **作为 Open Question 写进 PRD**,不要静默假设。
- 涉及业务域现状的语句,优先引用 `../context/domains/<域>.md`,不重复定义。

## 默认不预加载

进入会话不要一上来读完 `../context/` 和 `standards/`。每个 skill 自己声明它需要哪些,按需加载。开局协议明确了"读哪个 domain"——只读那一个,骨架 🚧 跳过。

## 此目录的结构

| Path | Purpose |
|---|---|
| `skills/explore-idea/` | 发散 — 模糊想法 → 交接物(运行在 Claude Code) |
| `skills/idea-to-prd/` | 收敛 — 交接物/原始想法 → 正式 PRD |
| `skills/prd-to-feishu/` | 渲染 — PRD → 飞书 markdown + 触发回写 domains |
| `standards/` | 硬规范:prd-template / data-field-standard / naming-conventions + 通用 lessons-learned |
| `scripts/` | 机械质检 |
| `output-formats/` | 飞书等输出目标的格式说明(skill 引用) |
| `prds/<product>/<PRD-ID>/` | PRD 文件夹(prd.md + inputs/ + assets/) |

## 与外部的关系(从顶层看)

- `../context/` 与 `../prd-review/` 共享 — 改 context(特别是 domains)等于动两个 harness 的根基,且必须经沉淀协议(用户 y 后才写)。
- `../references/` 是只读外部库 — 即兴查阅可以,但**不引用为本团队权威**。
- `../prd-review/` 是独立 harness — 不在本目录内即兴评审。
