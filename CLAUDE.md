# PRD Writer 工作区 — 主路由

这是 PRD 写作 + 评审 + 周边的统一工作区。你(Claude Code)从这里启动时,**先读完本文件,再进具体子目录**。

## 第一原则:这是用户的真实产品工作流,不是练习场

用户做的是**数据标注平台**:`dino`(海外,已上线)+ `apex`(中国,建设中),各含 admin/portal/考培三个平台。所有 PRD 都为这两个产品服务。详见 `context/`。

任何"帮我做 X"的请求,先判断 X 落在下面哪条主流程上;别即兴。

## 主流程闭环

```
[模糊想法]
   │
   ▼  发散(开局协议:问产品 → 分配 PRD ID → 建文件夹)
prd-writing/skills/explore-idea         "帮我想想 / 发散一下 / 0 到 1"
   │
   ▼  收口前必读 glossary + 相关 domains 做对齐检查
   ▼  产出 prds/<product>/<PRD-ID>/inputs/explorations/<topic>.md
prd-writing/skills/idea-to-prd          "帮我写个 PRD"
   │
   ▼  过程中触发"沉淀提示"(新事实是否进 domains/?用户 y/n)
   ▼  产出 prds/<product>/<PRD-ID>/prd.md
prd-writing/scripts/check-*.py          机械质检(必跑)
   │
   ▼
prd-review/(独立 harness)               "审一下这个 PRD"
   │
   ▼  通过后
prd-writing/skills/prd-to-feishu        "转飞书格式" → prd.feishu.md
   │
   ▼  转飞书后立即触发反向回写提示
context/domains/<域>.md                 PRD 上线即新现状,沉淀回写
```

任何一步都可以单独触发,但**不能跳步反向**(没写完就别转飞书;没评审就别发飞书)。

## 路由:用户说什么 → 你做什么

| 用户意图 / 关键词 | 走哪里 | 备注 |
|---|---|---|
| "帮我想想 / 发散一下 / 这想法靠谱吗 / 0 到 1" | `prd-writing/skills/explore-idea/SKILL.md` | 不写 PRD,只产交接物 |
| "帮我写个 PRD / 写需求文档" | `prd-writing/skills/idea-to-prd/SKILL.md` | **执行开局协议 5 步后**再问需求 |
| "修改 / 补充 / 重写 已有 PRD" | 直接打开 `prd-writing/prds/<product>/<PRD-ID>/prd.md`,按 `prd-writing/standards/` 改 | **不要重启 idea-to-prd**,会丢已有上下文 |
| "跑下质检 / 检查完整性 / 验证字段" | `python prd-writing/scripts/check-completeness.py prds/<product>/<PRD-ID>/prd.md` + `check-data-fields.py` | 机械检查,judgment 类归 skill |
| "审一下这个 PRD" | 切换到 `prd-review/`,读其 `CLAUDE.md` | 独立 harness,不要在 prd-writing 里即兴评审 |
| "转飞书格式" | `prd-writing/skills/prd-to-feishu/SKILL.md` | 产出 `prd.feishu.md`,**结尾自动提示回写 domains** |
| "做个飞书白板 / 流程图" | `references/output-formats/beautiful-feishu-whiteboard/SKILL.md` | 外部 skill,只读引用 |
| "标注员是什么 / XX 字段什么意思 / 谁是 stakeholder" | 查 `context/` 的 glossary / personas / stakeholders / domains | **绝不编造领域名词** |
| "招募域 / 结算域是什么样" | 查 `context/domains/<域>.md`(已填充才有用;骨架 🚧 跳过) | 5 个域:recruitment / testing-training / annotation / quality-check / settlement |
| 其他模糊请求 | 先用 AskUserQuestion 澄清"你想要哪一步" | 不猜 |

## 写新 PRD 的开局协议(idea-to-prd 和 explore-idea 都遵守)

**收到"帮我写 PRD"/"发散一下"类请求,第一动作 5 步,雷打不动:**

1. **问产品线**:dino 还是 apex?
2. **看现有最大 ID**:`ls prd-writing/prds/<product>/`,新 PRD = 最大编号 + 1
3. **建文件夹**:`mkdir -p prd-writing/prds/<product>/<PRD-ID>/inputs/explorations`(发散) 或 `<PRD-ID>/` 直接(写作)
4. **ls inputs/**:看任务级输入有什么(发散物、会议、参考)— **不读内容**,需要时再读
5. **读相关 domains**:根据用户描述功能落在哪个域,读 `context/domains/<域>.md`(已填充才读;骨架 🚧 跳过)

5 步完成后才开始问需求。

## 三层 context 协议(知识在哪里、什么时候读)

```
Layer 1 — 字典型领域事实(稳定,跨 PRD 通用)
   context/glossary.md          名词
   context/user-personas.md     外部用户
   context/stakeholders.md      内部协作角色
   context/pm-learnings.md      PM 视角教训

Layer 2 — 业务域运作说明书(现状快照,有版本演进)
   context/domains/recruitment.md      招募域 🚧
   context/domains/testing-training.md 考培域 🚧
   context/domains/annotation.md       标注执行域 🚧
   context/domains/quality-check.md    质检域 🚧
   context/domains/settlement.md       结算域 ✅(已填充)

Layer 3 — 跨 PRD 通用原始素材(口语化、未提炼)
   context/raw-inputs/INDEX.md         一行一份的极简索引
   context/raw-inputs/*.md             会议演示、整体业务访谈等

任务级 — 跟着 PRD 走(不在 context/ 里)
   prd-writing/prds/<product>/<PRD-ID>/inputs/
     ├── meetings/      ├── interviews/   ├── references/
     ├── notes/         └── explorations/
   ← 子目录用到才建,不预建空目录
```

**Claude 默认读取规则**:
- 启动时**只读本 CLAUDE.md + prd-writing/CLAUDE.md**,其他都不预读
- 任务命中某域 → 读对应 `domains/<域>.md`
- 任务命中某 PRD → ls 该 PRD 的 inputs/(不读内容),按需深入
- 跨任务通用素材 → 读 `raw-inputs/INDEX.md` 看有哪些,按需加载

## 沉淀协议(raw → domains → 字典)

**raw 原始素材 → domains 业务理解**:
- 由 **idea-to-prd skill 在写 PRD 过程中**触发提示——遇到一条事实判断为"领域级",问用户 y/n
- **绝不擅自写 domains**,只有用户 y 才动手

**PRD 上线 → 反向回写 domains**:
- 由 **prd-to-feishu skill 在生成飞书版后**触发提示——列出本 PRD 涉及的现状变更候选,问用户 y/n
- PRD 是增量变更书,合并后 domains 必须更新成新现状

**评审过程发现新事实 → 回写 context**:
- 由 **prd-review SKILL.md 结尾"沉淀回写"段**触发(评审完成后)

## 动作前护栏(在任何 skill 里都成立)

凡涉及 PRD 文件读写,**先验证以下事实再开口问需求**:

1. **是哪个产品线?** 用户说"那个新功能" — 你不知道是 dino 还是 apex。**先问,不要默认 apex**。
2. **PRD ID 是否已分配?** 看 `prd-writing/prds/<product>/` 现有编号。新 PRD 编号 = 该目录最大编号 + 1。
3. **有没有 PRD 文件夹?** 新写就建,改旧就找 `prds/<product>/<PRD-ID>/`。
4. **inputs/ 里有什么?** ls 一下;有发散物、会议记录,**先看再问**,避免重问。
5. **相关 domains/ 是否已填充?** 是 → 读;骨架 🚧 → 跳过。

护栏不通过时:**问,不要猜**。

## 兄弟目录愿景:你能看到什么、不能动什么

| 目录 | 性质 | 你能做的 |
|---|---|---|
| `prd-writing/` | **主 harness**(你写 PRD 的工作区) | 读写 |
| `prd-review/` | **独立 harness**(评审,自己的 SKILL.md + moderator) | 切换进入后读写;在 prd-writing 里别即兴评审 |
| `context/` | **共享领域知识**(三层:字典 / domains / raw-inputs) | 读为主;写 domains/glossary/personas 需谨慎,因为 prd-review 也依赖,且必须经沉淀协议(用户 y 后才写) |
| `references/` | **外部参考库,只读** | 读取借鉴;**不修改原文,不直接引用为权威**(它们记录的是其他团队的实践,不是本团队约定) |
| `tools/` | **运行时工具**(larkbridge 等) | 不属于 PRD 写作流程;除非用户明确说要用,否则别动 |
| `archives/` | **归档**(过时分享稿、preview HTML 等) | 不参与当前工作流;查阅可读 |

## references/ 的两个子分类

- `references/pm-methodology/` — PM 方法论(`lenny-skills` 86 个 RefoundAI skill、`linear` 13 篇 Linear 方法文)。**只读参考**。在 idea-to-prd / explore-idea 内部已经吸收了关键原则;直接引用前先问自己:"已经焊进 skill 里了吗?"
- `references/output-formats/` — 输出格式 skill(`beautiful-feishu-whiteboard`)。**外部 skill**,可调用其 SKILL.md 协议但不修改其文件。

## 知识只有两类(不要再增加门类)

详见 `prd-writing/CLAUDE.md`:
1. **领域事实** → `context/`(三层结构如上)
2. **怎么做事的规则** → 焊进对应 skill 内部

外部即兴写下的临时洞察 → 不留;真有价值 → 进对应 skill 的红线清单或 `prd-writing/standards/lessons-learned.md`。

## 不做的事

- ❌ 即兴在 `prd-writing/` 里跑评审(去 `prd-review/`)
- ❌ 把 `references/` 的内容当本团队权威(它们是别的团队的实践)
- ❌ 跨产品线套用(dino 的逻辑直接搬给 apex,中国海外场景不同)
- ❌ 没有 PRD ID 和产品线时直接开问需求(先执行开局协议 5 步)
- ❌ 修改已有 PRD 时启动 idea-to-prd(会丢上下文,直接编辑 `prd.md`)
- ❌ 未经用户 y 自动写 `context/domains/*.md` / `glossary.md` / `personas.md`
- ❌ 预建空的 inputs 子目录(meetings/interviews/...),用到才建
