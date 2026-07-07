# Context Raw Inputs Index

> **本目录是什么**:**跨 PRD** 都可能参考的原始素材(整体业务演示、跨项目访谈、行业研究等)。
>
> **本目录不是什么**:某个具体 PRD 的会议记录/访谈——那些应放在 `prd-writing/prds/<product>/<PRD-ID>/inputs/` 下。
>
> **Claude 怎么用这个文件**:启动时**只读本 INDEX 表**,不预加载 raw 本体。当用户提到的主题与下表某行的 `topic` 命中、或当前任务需要补充背景时,再加载对应 `path`。

## Index

| Date | Type | Path | Topic | Related Domains | Status |
|---|---|---|---|---|---|
| 2026-06-09 | demo-recording | `2026-06-09-platform-full-flow-demo.md` | 数据标注平台全流程演示(从招募→考培→标注→质检→结算) | recruitment, testing-training, annotation, quality-check, settlement | ✅ harvested: domains/{recruitment,testing-training,annotation,quality-check,settlement}.md (2026-06-15) |

## 维护协议

**新增一份 raw 素材到本目录的判断**:
- 它至少**对 2 个以上 PRD** 都有参考价值 → 放这里
- 只服务一个 PRD → 放 `prds/<product>/<PRD-ID>/inputs/`

**沉淀(sediment)协议**:
- raw 里的事实**反复出现且稳定** → 提炼进 `../domains/<对应域>.md` 的"关键约束 / 业务规则"段
- 提炼后,**回写**本 INDEX 的对应行 `Status` 为 `✅ harvested: <去向>`
- 提炼后,在 raw 文件顶部加 `## Harvested` 段,列举已沉淀条目(避免重复沉淀)

**Status 取值**:
- `📚 reference` — 仅供查阅,未提取
- `⏳ pending` — 待提取
- `✅ harvested: <去向>` — 已沉淀,后续主要看 domains/
