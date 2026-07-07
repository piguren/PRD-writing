# Naming Conventions

Consistent names make PRDs greppable and traceable from idea → spec → ticket → QA.

## PRD files

每个 PRD 是一个**文件夹**，主文件叫 `prd.md`：

```
prds/<product>/<PRD-ID>/
├── prd.md                    PRD 正文(权威存档)
├── prd.feishu.md             (可选)飞书渲染版,由 prd-to-feishu 生成
├── inputs/                   任务级输入素材
│   ├── meetings/             业务方对齐会议、内部讨论
│   ├── interviews/           用户/客户访谈
│   ├── references/           业务方资料、外部参考
│   ├── notes/                你的草稿、想法
│   └── explorations/         explore-idea 阶段的发散交接物
└── assets/                   PRD 引用的图片、SVG、白板照片等
```

**惰性建子目录**:`inputs/` 下的 5 个子目录**用到才建**,不要预建空目录。
- 例:这次只有会议记录 → 只建 `inputs/meetings/`。
- 例:有发散交接物 → 只建 `inputs/explorations/`。

**示例完整路径**:`prds/dino/DINO-042/prd.md`

## PRD IDs

`<PRODUCT>-<NNN>` where PRODUCT is `DINO` or `APEX`, NNN is a zero-padded sequence.

- `DINO-001`, `DINO-042`, `APEX-007`
- Allocate the next free number per product. Never reuse a retired number.

## Requirement IDs

Within a PRD: `REQ-<NNN>`, scoped to that PRD (so `DINO-042` and `APEX-007` can both have `REQ-001`).

To reference across documents, qualify: `DINO-042/REQ-003`.

## Field names

`snake_case` — full rules in `standards/data-field-standard.md`.

## Statuses (PRD lifecycle)

Exactly these values, in this progression:
`draft` → `in-review` → `approved` → `shipped` → `deprecated`

A PRD that's abandoned goes straight to `deprecated` with a one-line reason in the frontmatter or top of the doc.

## General

- English for IDs and field names; the PRD prose can be in Chinese.
- Kebab-case for filenames and slugs, snake_case for data fields, SCREAMING for ID prefixes.
- Use glossary terms (`../context/glossary.md`) verbatim — don't paraphrase a defined term.
