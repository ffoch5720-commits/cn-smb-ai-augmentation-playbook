# 中国中小企业（15–100 人）AI 增能落地手册（`v0.1` 框架稿）

> **一句话定位**：面向 15–100 人中国传统/半数字化中小企业的「增长不增编 × 编外学徒制」AI 轻量落地手册——含 A/B 类真账 ROI 计算器、15 分钟老师傅访谈采矿模板、Day 0–14 安全施工表与非科班业务负责人双盲验收协议。
>
> **English Summary**: *A lightweight, CC-BY-4.0 Chinese AI adoption playbook for 15–100 person traditional SMBs (`cn-smb-ai-augmentation-playbook`). Built around "growth without headcount expansion" and an "apprentice-in-the-loop" model—providing A/B-type ROI accounting (with a zero-dependency Python calculator), a 15-minute domain-expert interview guide, a Day 0–14 low-risk rollout schedule, and a business-owner AI verification protocol. Status: v0.1 framework draft (unverified in live client deployments).*

> ⚠️ **版本边界声明（v0.1）**：本仓库为**未经真实企业客户现场端到端实测验证**的轻量框架稿，所有企业算例与 Skill 测试集均为显式标注的 `[虚构算例 / 合成测试样例]`，仅演示方法论与计算口径，不构成任何收益承诺。作者署名：**FOCH**，采用 [CC BY 4.0](./LICENSE) 协议开源（欢迎在保留署名的前提下自由商用与改写）。

---

## 目录导航

| 模块 | 文件 | 核心用途 |
| :--- | :--- | :--- |
| **真账算账** | [01-triage-and-roi.md](./01-triage-and-roi.md) | **A/B 两类中小企业分诊与真账 ROI 公式**（现金与内部工时分账、防重复扣减） |
| **可执行工具** | [tools/roi_calculator.py](./tools/roi_calculator.py) | **零依赖 Python 3 真账 ROI 计算器**（附 [tests/test_roi_calculator.py](./tests/test_roi_calculator.py) 单元测试） |
| **采矿与模板** | [02-master-interview-and-skill-card.md](./02-master-interview-and-skill-card.md) | **15 分钟老师傅口述采矿提纲 + 带脱敏白名单的空白 Skill 卡** |
| **满血样例** | [examples/sk001_inquiry_demo.md](./examples/sk001_inquiry_demo.md) | **`[合成样例]` 完整非标询盘 Skill 卡 + 8 题红线拦截自测集** |
| **14 天施工** | [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md) | **中小企业 Day 0–14 轻量施工表**（预算与安全硬闸门、同步废止旧表、撤催报验真） |
| **历史纠偏** | [04-historical-analogy-pitfalls.md](./04-historical-analogy-pitfalls.md) | **历史类比的误用提醒**（纺织机/ATM 哪些能借、哪些照搬必翻车） |
| **来源核验** | [05-sources-and-verification.md](./05-sources-and-verification.md) | **公开来源与核验状态台账**（逐条标明原文 / 二手转述 / 单平台样本边界） |
| **管 AI 协议** | [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) | **非科班业务负责人 AI 协作与双盲验收协议**（先问清单 + 盲出/审稿分步 + 验收回执） |

---

## 快速体验：30 秒本地跑通真账 ROI 计算器

纯 Python 3 标准库，零外部依赖、老电脑拔网线即可运行：

```bash
# 运行内置 A 类虚构算例（默认输出中文明细与止损预警）
python3 tools/roi_calculator.py --demo a

# 运行内置 B 类虚构算例（演示基线减损口径，防重复扣减）
python3 tools/roi_calculator.py --demo b

# 运行全部单元测试
python3 -m unittest discover -s tests -v
```

---

## 中小企业老板最常问的 5 个问题（FAQ）

**1. 30 人的传统中小企业，没有程序员，适合上 AI 吗？**
适合，但绝不能照搬大厂重数仓或半年定制模型。只挑 1–2 个高频、容错度较高、依赖老员工经验的非结构化环节（如杂乱询盘初筛、方案草稿、客诉归因），先把钱的真账算清楚，用 14 天轻量试跑验真，跑不过账立刻叫停。

**2. 员工每天省下 1 小时，能算成公司多赚了钱吗？**
不能。如果公司本身需求已饱和（B 类企业），员工省下的 1 小时既没多接单也没减工资，就不等于现金利润。B 类企业只认“相对上线前基线实降的返工赔付 + 新人提前独立上手的有效产出”，详见 [01-triage-and-roi.md](./01-triage-and-roi.md)。

**3. 买了 AI 工具，为什么员工要么不用，要么刷聊天量应付检查？**
两大死因：① 把“Token 消耗/使用率”写进 KPI 触发刷量表演；② 旧台账不废止导致员工多干一道活，或员工担心“交完经验就被裁”。解法是取消一切投入量 KPI、公开承诺试点期不因提效倒扣编制、同步废止对应旧手续，撤掉催报后看 Day 14 自然回头率（见 [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md)）。

**4. 把客户聊天记录、报价单喂给 AI，会不会泄密或乱承诺吃罚单？**
直接整段粘贴公网 AI 风险极高。必须在 Day 0 建立**输入前强制脱敏与可外发字段白名单**（剔除客户姓名、手机号、地址、涉密底价），工资表与核心财务底账物理隔离禁入 AI 层，并且由业务员人工复核后才能发出（见 [02-master-interview-and-skill-card.md](./02-master-interview-and-skill-card.md) 与 [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md)）。

**5. 老板不懂代码，怎么防 AI 一本正经胡说八道、顺着自己拍马屁？**
用 [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) 的 4 条硬规则：7 类高危动作先问人、查无实据必须回「根据现有资料无法确认」、重要决策走“脱敏后异构双盲出方案 + 独立反向挑刺”、交付强制拆清「已实测项 / 未实测项」并由真人勾选验收回执。

---

## 为什么这套手册只聚焦“15–100 人中小企业”？

GitHub 上已有优秀的大厂内部赋能手册（如 `github/ai-adoption-playbook`）和面向工程师的全栈技术指南。本手册专注补齐**无算法团队、现金流紧、靠老师傅口口相传运转的中国中小企业**这一块轻量落地拼图，欢迎一线实干派提交 Issue 补充反例与实测数据。
