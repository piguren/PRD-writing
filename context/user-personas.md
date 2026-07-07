# User Personas

Every PRD requirement must be grounded in at least one persona below. If a requirement can't be attributed to a persona, it's a system requirement masquerading as a product requirement — treat it with skepticism.

> ⚠️ 「项目经理」persona 与平台地图基于用户直接描述，较可靠；标注员/财务的 Goals 与 Quote 含推断成分，未经用户研究验证，请在真实访谈后修订或证伪。

## 产品与平台地图（persona 涉及的范围）

我们是**数据标注平台**：承接客户标注项目，招募管理标注员完成标注，再结算发钱。术语定义见 `context/glossary.md`，此处仅作 persona 定位用。

**两个产品**：`dino`（海外版，已上线）、`apex`（中国版，建设中，从 dino 改造而来）。
**每个产品内含三个平台**：

| 平台 | 面向 | 用途 |
|---|---|---|
| **admin** | 内部人员（项目经理、财务等） | 项目运营后台：建项目、管标注员、结算等 |
| **portal** | 标注员（外部） | 注册 / 登录 / 报名标注岗位 |
| **考培平台** | 标注员 + 项目经理 | 标注员：考试、标注；项目经理：新建考试、配置 |

> APEX-001 = apex 产品的 admin 平台、结算功能的中国场景重构。

---

## 项目经理（PM）— 销售 + 全程运营协调者【主 persona，内部】

**Who they are:** 数据标注平台的项目经理，一个人横跨销售与交付：对外**找大客户、谈合作**拿下标注项目；对内统筹整个运营——拿到客户数据集后，在平台**招募标注员、新建并配置考试、统筹标注进度**，项目完成后**结算给标注员发钱**。是 admin 平台的主力用户，也在考培平台建考试。

**主要使用平台:** admin（主战场）、考培平台（建考试 / 配置）。

**Goals:**
- 主要：拿下并按质按时交付客户项目，过程中招到足够合格的标注员。
- 次要：让标注员的结算**又快又准**地完成，且金额可追溯到人。

**Pain points today:**
- 结算单逐人逐条录入耗时、易误填（见 APEX-001），单张 30 人约 10 分钟。
- 一人身兼销售与运营，注意力被多平台、多环节切割。
- 一个项目的标注员数量多，招募、考核、标注、结算跨多个平台协调。
- **结算时需要剔除部分人**：国内是结果导向/压榨式用工——干得不好这次就不给钱，所以发起结算时一定会想踢掉一批人；但平台没有质量基础数据支撑筛选，只能人工挑（如导入/粘贴邮箱再勾选）。当前结算只给「全量+全选」，缺筛选/剔除，是迟早要补的真需求（见 `domains/settlement.md`）。

**Technical comfort:** Medium —— 熟练使用后台类工具，但厌恶流程里的多余步骤。

**Key behaviors:**
- 对外销售 + 对内重度使用 admin 后台，按项目在考培平台配考试。
- 结算是按周期（月度）的批量操作，平时不常进结算模块。
- 提交结算前自查金额；被财务驳回后需快速定位改正。

**Representative quote:** "我对外要谈客户，对内还要招人、配考试、发钱——后台每一步都别给我添堵，结算让我直接把每个人的钱填了提交就行。"

**对应需求：** APEX-001 全部 REQ。

---

## 标注员（Annotator）— 平台的标注劳动力【外部，数量最多】

**Who they are:** 通过 portal 注册报名、在考培平台通过考试后，承接并完成数据标注工作的人（可能是兼职 / 众包 / 外包）。是结算单里被发钱的对象（payee），也是 portal 与考培平台的主要用户。

**主要使用平台:** portal（注册 / 登录 / 报名岗位）、考培平台（考试 / 标注）。

**Goals:**
- 主要：找到并通过标注岗位的报名与考试，高效完成标注任务。
- 次要：报酬**准确、按时**到账。

**Pain points today（含推断，待验证）:**
- 岗位可得性 / 报名流程是否清晰。
- 考试与上手的摩擦。
- 结算金额出错或延迟会直接打击信任。

**Technical comfort:** Low–Medium —— 会用标注工具，但对复杂注册 / 考试流程容忍度低。

**Key behaviors:**
- 路径：注册 → 报名岗位 → 考试 → 标注 → 拿结算。
- 高频、大批量；个体产出差异大。

**对应需求：** APEX-001 的结算对象；portal 与考培平台的主用户（未来相关 PRD 的核心 persona）。

---

## 财务 / 其他管理员（Finance / Admin）— 结算审核与归责方【内部，只读创建】

**Who they are:** 内部审核角色，在打款前复核结算单、需要可追溯（谁创建、谁改的）。对结算单创建只读。

**主要使用平台:** admin。

**Goals:**
- 主要：打款前确保结算金额正确、责任可追溯。

**Pain points today:**
- 结算单列表页看不到创建人，敏感金额出问题时归责链路长（见 APEX-001）。

**Technical comfort:** Medium

**Key behaviors:**
- 以复核 / 审视为主，不录入；关注"谁建的、改了什么"等元信息。

**对应需求：** APEX-001 REQ-002（列表页新增创建人）。

---

<!-- 
Persona writing guide:
- Base personas on real user research, not internal assumptions
- Each persona should generate different product decisions — if two personas always agree, merge them
- List personas in order of priority (primary user first)
-->
