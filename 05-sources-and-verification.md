# 05｜公开来源与核验状态台账

> **防编造与溯源纪律**：
> 本手册不搬运任何未授权论文原件或付费课程资料，仅列出形成本框架所参考的公开文献、开源项目与行业报道，并逐条诚实标注核验层级与适用边界：
> - **`已核一手原文/逐字稿`**：作者在整理本手册前完整核对过原文论文、官方文档或公开视频逐字稿；
> - **`公开媒体/二级转述`**：来自公开财经/科技媒体报道或访谈转述，**非审计财报**，引用时不得当成绝对精确财务数据；
> - **`非随机样本/边界受限`**：一手厂商报告或社区讨论揭示了真实高频痛点，但不可直接外推为全行业均值。

---

## 一、思想框架与学术文献

| 编号 | 文献 / 作者 / 年份 | 核验状态 | 公开检索入口 / 链接 | 本手册借鉴的核心观点与使用边界 |
| :--- | :--- | :--- | :--- | :--- |
| `S01` | Erik Brynjolfsson, *The Turing Trap: The Promise & Peril of Human-Like Artificial Intelligence* (Stanford / Daedalus, 2022) & Brookings 公开演讲 | **已核一手原文/逐字稿** | 论文题目公开可检（Stanford Digital Economy Lab / Daedalus 2022） | 区分“纯模仿替代（Automation）”与“能力增能（Augmentation）”；提出 `AI in the Loop, Humans in Charge` 思路。注：原文“技术与无形组织配套 1:9”为宏观经济估算框架，非单家小厂预算比例。 |
| `S02` | Daron Acemoglu, David Autor, Simon Johnson, *Pro-Worker AI* (MIT Shaping the Future of Work Initiative, 2026) | **已核一手原文** | MIT Shaping the Future of Work Initiative 公开报告 | 提出以“是否创造新任务、抬高人类判断价值”界定亲劳动者 AI；强调技术路线选择决定劳动者收益而非技术宿命。 |
| `S02b` | Isabella Loaiza & Roberto Rigobón, *The EPOCH of AI: Human-Machine Complementarities at Work* (MIT Sloan, 2024–2025) | **已核公开介绍页与框架** | `https://mitsloan.mit.edu/ideas-made-to-matter/these-human-capabilities-complement-ais-shortcomings` | 提出人类难以被 AI 简单替代的 5 维互补能力框架 EPOCH（共情、在场、判断、创造、领导力）。 |
| `S03` | Ethan Mollick, *Centaurs and Cyborgs on the Jagged Frontier* / *Secret Cyborgs*（One Useful Thing）及企业 AI 采纳公开访谈 | **已核一手文章 / 访谈转述边界** | `https://www.oneusefulthing.org/` | 揭示 BCG 实测中的“锯齿前沿”（盲区盲信反降准确率）与一线员工因恐惧监管/加活而隐瞒用 AI 的“秘密赛博格”现象；强调必须同步废止旧流程。注：访谈引述的调查数据属特定美国样本，未作独立复核，不可直接等价于中国传统小厂比例。 |
| `S04` | James Bessen, *Toil and Technology* (IMF Finance & Development, 2015) & *How Computer Automation Affects Occupations: Technology, Jobs, and Skills* (Boston Univ. Working Paper) | **已核一手原文** | `https://www.imf.org/external/pubs/ft/fandd/2015/03/bessen.htm` | 提供 19 世纪动力纺织机与 ATM 后银行柜员（1988–2004 美国城市网点 20→13、2000 年后全美 FTE 年增约 2.0%）及电脑拉大技能收入差距的历史实证。本手册在 `04` 中已明确限制其外推条件。 |

---

## 二、全球开源同路人与开放数据集

| 编号 | 项目 / 机构 | 核验状态 | 公开地址 | 与本手册的关系 |
| :--- | :--- | :--- | :--- | :--- |
| `O01` | **GitHub `ai-adoption-playbook`** | **已核开源原文** | `https://github.com/github/ai-adoption-playbook` (CC-BY-4.0) | 阐明“AI 落地本质是组织与人的问题”，提出草根倡导者、安全护栏与实践社区等支柱；本手册借鉴其开放理念，裁剪适配中国 15–100 人传统民企。 |
| `O02` | **Stanford SALT Lab `WORKBank`** | **已核官网与研究说明** | `https://futureofwork.saltlab.stanford.edu/` | 基于 1,500 名一线员工、104 类职业、844+ 任务调研提出人类自主权量表（HAS）；原文统计硅谷创业公司目标任务映射中合计约 41.0% 落在**低优先级区与员工抵制“红灯区”的合并区间**。 |
| `O03` | **Anthropic Economic Index** | **已核论文摘要与公开页（单平台样本）** | `https://arxiv.org/abs/2503.04761` | 基于 **Claude 单平台**交互数据分析显示现实世界大量交互更偏向人机协作增能（Augmentation）而非纯无人自动化；属单平台样本，不可直接外推至全行业所有模型。 |

---

## 三、企业 AI 部署真实痛点与行业一手观察

| 编号 | 信源类型 | 核验状态 | 适用边界声明 |
| :--- | :--- | :--- | :--- |
| `E01` | OpenAI / Anthropic 2025–2026 企业部署与 FDE 公开技术文章及企业报告 | **已核一手公开文 / 非随机样本** | 提供“通用知识办公首要瓶颈转向组织就绪度”“Demo 到生产需 Evals 真题集”“审批弹窗高通过率致监督疲劳”“Skills/Plugins 复用删减定制胶水代码”等一线工程观察。注：访谈样本偏欧美科技与大中型企业，本手册仅提取经裁剪后的轻量安全与体验原则。 |
| `E02` | 公开科技/财经媒体对海外金融科技公司（如 Klarna 客服回流专访）及国内大厂 AI 考核、算力预算、大型实体企业提效表态的报道（2025–2026） | **公开媒体/二级转述（未经独立审计）** | 支撑“纯 AI 替代反噬体验”“Token 消耗/采纳率进 KPI 易催生表演式使用”“动态 Agent 成本需设预算池与熔断”等反模式警示；具体未具名公司财务与用量传闻一律不作为精确基准引用。 |
| `E03` | 开发者与一线从业者公开社区讨论（如 V2EX、Hacker News） | **社区非随机样本** | 有效暴露“AI 产出过载致下游 Review 堵死”“强推指标诱发抵触”等真实一线心态，但研发人群痛点排序不等同于传统非研发班组，本手册已做场景隔离。 |

---

## 四、后续版本（`v0.2+`）证据升级计划

本 `v0.1` 框架稿仅代表理论与经验起点。后续迭代将严格遵循**「无实测不改口径」**：
- [ ] 补齐真实脱敏（或完全虚构但经一线校验的）多行业 Skill 卡样例；
- [ ] 记录真实 15–100 人企业普通班组跑完 Day 0–14 的反例、失败原因与修正后的止损参数；
- [ ] 持续核对并补齐所有引用条目的直达稳定链接（DOI / 官方存档页）。
