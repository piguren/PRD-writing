# Glossary

Canonical terms for this product. Use these exact names in PRDs, UI copy, API fields, and conversation. Never invent synonyms — consistency reduces coordination cost.

---

## 产品与平台（两层结构）

我们是数据标注平台，有**两个产品**，每个产品内含**三个平台**：

| Term | Definition | Do NOT say |
|---|---|---|
| **dino** | 海外版产品（已上线）。结算等逻辑按海外口径设计。 | 海外版（口语可，文档统一用 dino） |
| **apex** | 中国版产品（建设中），从 dino 改造而来以适配中国场景。当前结算为**过渡形态，最终将整体重构**（见 `domains/settlement.md`）。 | 中国版 |
| **admin** | 面向内部人员（项目经理、财务等）的运营后台。 | 后台、管理端 |
| **portal** | 面向标注员的门户：注册 / 登录 / 报名岗位。 | 官网、注册站 |
| **考培平台** | 标注员考试 + 标注；项目经理新建考试 + 配置。 | 考试系统、培训平台 |

> dino 和 apex 各自都包含 admin / portal / 考培平台。写 PRD 时在 frontmatter 用 `product: dino` 或 `product: apex` 标产品，正文里点明涉及哪个平台。

## 业务术语

| Term | Definition | Do NOT say |
|---|---|---|
| **项目经理** | 承担销售 + 全程运营协调的内部角色，结算单的创建人。 | PM、运营 |
| **标注员** | 经 portal 报名、考培平台考试后承接标注工作的外部劳动力，结算的发钱对象。 | 工人、众包、annotator |
| **结算单** | 一个项目里给一批标注员发钱的单据，一张单含多人金额；提交后流转至付款单。 | 工资单（≠付款单，见下） |
| **付款单** | 结算单的**下游聚合单据**，是独立实体。会把**多张结算单、同一人的多次结算聚合成一条**记录去打款。**不要当成结算单的同义词**——它们是上下游两个对象。 | 结算单（二者不可混用） |
| **云打款平台** | apex（中国）实际打款走的通道，对应 dino（海外）的 Stripe / PayPal。 | 打款渠道 |

---

<!--
How to add a term:
1. Add the row to the table above
2. If this term replaces a previously used term, add the old term to the "Do NOT say" column so it stays banned
3. If the term affects data field names, update standards/data-field-standard.md

Signs a term belongs here:
- It appears in 3+ PRDs
- Different people use different words for the same thing
- It has a non-obvious meaning in your domain
-->
