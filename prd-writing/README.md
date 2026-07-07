# PRD Writing Harness

A Claude-powered workspace for writing, validating, and formatting PRDs.

## Quickstart

```
# Explore a fuzzy idea (divergent thinking before writing a PRD)
Tell Claude: "帮我想想 [想法]" / "发散一下 [想法]"
Claude will follow skills/explore-idea/SKILL.md and produce a handoff doc.

# Write a PRD from an idea (convergent — uses the explore handoff if present)
Open Claude Code in this directory, then describe your feature idea.
Claude will follow skills/idea-to-prd/SKILL.md automatically.

# Convert an existing PRD to Feishu format
Tell Claude: "Convert prds/dino/DINO-042/prd.md to Feishu format"

# Validate a PRD
python scripts/check-completeness.py prds/dino/DINO-042/prd.md
python scripts/check-data-fields.py prds/dino/DINO-042/prd.md
```

## 我要写新 PRD,材料放哪?

**PRD 是文件夹,不是单文件**:

```
prds/<product>/<PRD-ID>/
├── prd.md                        ← PRD 正文
├── prd.feishu.md                 ← 飞书版(可选)
├── inputs/                       ← 你的任务级输入素材
│   ├── meetings/                   业务方对齐会议、内部讨论
│   ├── interviews/                 用户/客户访谈
│   ├── references/                 业务方发的资料、外部参考(Excel/PDF/截图)
│   ├── notes/                      你的草稿、想法
│   └── explorations/               explore-idea 发散交接物
└── assets/                       ← PRD 引用的图片/SVG/白板照
```

**用到哪个子目录才建哪个**,不要预建空目录。

Claude 在跑 idea-to-prd 时:
- 第一动作就**问你产品线 → 看现有 ID → 建文件夹**
- 然后 `ls inputs/` 看你已经丢进来什么(**不会预读所有内容**)
- 追问到具体话题时才打开对应文件

**所以你的工作流**:
1. 创意萌芽 → 直接跟 Claude 说"帮我想想 XX" → 它会建好文件夹
2. 收到业务方会议记录 → 扔进 `prds/<product>/<PRD-ID>/inputs/meetings/`,文件名随意,Claude 会 ls 发现
3. 客户访谈逆字稿 → `inputs/interviews/`
4. PM 私下笔记 → `inputs/notes/`
5. 业务方甩的规格 PDF → `inputs/references/`

## Directory reference

| Path | Purpose |
|---|---|
| `../context/` | **Shared** domain facts(三层:字典 / domains 业务域 / raw-inputs 跨 PRD 原始素材)— common to prd-writing & prd-review; skills load when needed |
| `standards/` | Hard specs: prd-template, data-field, naming + general lessons-learned |
| `output-formats/` | Tool-specific formatting guides (Feishu, etc.) |
| `skills/` | Step-by-step workflows: explore-idea / idea-to-prd / prd-to-feishu |
| `scripts/` | Automated completeness and field validators |
| `prds/<product>/<PRD-ID>/` | PRD 文件夹(prd.md + inputs/ + assets/) |

## Maintaining this harness

- **New term?** Add it to `../context/glossary.md` (shared with prd-review) before using it in a PRD.
- **业务域有新理解?** Don't write `../context/domains/*.md` directly. 由 idea-to-prd 在写作过程中触发"沉淀提示",或 prd-to-feishu 在生成飞书版后触发"反向回写提示"——你 y 后 Claude 才写。
- **Learned a skill-specific gotcha?** Add it as a 红线 in that skill's checklist.
- **Learned a general, cross-skill gotcha?** Add it to `standards/lessons-learned.md`.
