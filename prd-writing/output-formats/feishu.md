# Feishu (飞书) Format

How to render a PRD for pasting into a Feishu doc. This is a **rendering target**, not a quality standard — content quality is governed by `standards/`. Used by `skills/prd-to-feishu/SKILL.md`.

## Why this file exists
Feishu's editor doesn't render Markdown identically to GitHub. A PRD that looks clean in the repo can break when pasted. These rules produce output that survives the paste.

## Rules

### Tables
- Feishu supports Markdown tables on paste, but **wide tables (5+ columns) get cramped.** For the Data Model and Requirements tables, keep columns ≤ 5 or split.
- Always include the header separator row (`|---|`).

### Headings
- Feishu maps `#`/`##`/`###` to its heading styles. Don't go deeper than `###` — `####` renders as plain bold and breaks the outline / 目录.

### Callouts
- Feishu has no Markdown callout syntax. Render emphasis blocks as a quoted line with an emoji prefix:
  - `> 🔴 **Open question:** ...`
  - `> ⚠️ **Risk:** ...`
  - `> ✅ **Decision:** ...`

### Checklists / status
- Use `- [ ]` / `- [x]`; Feishu converts these to its task list.
- Render PRD `status` as a colored emoji tag at the top: 🟡 draft · 🔵 in-review · 🟢 approved · 🚀 shipped · ⚪ deprecated.

### Code & field names
- Wrap field names and IDs in backticks; Feishu preserves inline code on paste.

### Links
- Cross-PRD references (`DINO-042/REQ-003`) stay as plain text — they're not clickable in Feishu unless a real doc link is pasted.

### What to strip
- Drop the YAML frontmatter block (`---`). Feishu shows it as literal text. Instead, render title + status emoji + author/date as the first lines of the doc body.

### Diagrams: PlantUML + screenshot (team convention); Feishu renders neither PlantUML nor SVG
- **流程图 / 状态机 / 泳道图 → 团队统一用 ` ```plantuml ` 代码块。** 飞书**不原生渲染 PlantUML**：PRD 里保留源码块（便于维护改图），另用 plantuml.com / 本地 PlantUML 渲染成图、截图插入，占位写 `> [图片] xxx`，提醒用户回填。
- **SVG 线框图 / 高保真 demo → 同样截图插入。** Feishu can't embed an SVG widget. Preview the SVG locally (e.g. a repo `.html` page) then screenshot.
- 不要用 mermaid（团队统一 PlantUML）。Rule of thumb: 逻辑（states/flow/roles）→ PlantUML 源码 + 截图；视觉布局（wireframe/UI）→ 截图。
- 例外：beautiful-feishu-whiteboard 生成的飞书可编辑画板是写进飞书的原生白板（非粘贴图），不走截图。

## Output checklist (the skill verifies these)
- [ ] Frontmatter converted to a header block, not left as `---` YAML
- [ ] No heading deeper than `###`
- [ ] No table wider than 5 columns
- [ ] Callouts converted to emoji-quote lines
- [ ] Status rendered as emoji tag
- [ ] Diagrams written as ```plantuml blocks AND rendered+screenshotted (no mermaid); SVG/UI mockups also screenshotted
