# 中国中小企业（15–100 人）AI 增能落地参考手册（`v0.2` 框架稿）

> **一句话定位**：写给面向 15–100 人中国传统中小企业的**一线 AI 落地顾问 / 售前交付人 / 务实老板**——**不颠覆企业原有格局、不替老板硬改薪酬与人事制度**，从一线第一性原理出发，专注解决真正决定成败的 3 件事：**怎么低阻力卖出去（种下种子）、怎么让普通员工零负担用起来、怎么靠清晰验收尺子稳稳收回尾款**。
>
> **English Summary**: *A practical, CC-BY-4.0 Chinese AI adoption reference playbook (`v0.2` draft) for 15–100 person traditional SMBs in China (`cn-smb-ai-augmentation-playbook`). Built from the frontline advisor/FDE perspective—avoiding disruptive org overhauls while focusing on 3 core goals: low-friction adoption, genuine frontline usage, and clear milestone acceptance. Incorporates 5 waves of Chinese enterprise empirical evidence (1895–2026), A/B-type ROI accounting (with a zero-dependency Python calculator), a 20-order reverse data guide, and a business-owner AI verification protocol. Status: v0.2 reference draft (unverified in live client deployments).*

> ⚠️ **性质与边界声明（v0.2 必读）**：
> 1. **仅作参考框架与沟通种子，非强加给企业的颠覆式改革方案**：外来顾问/服务商不介入企业核心权力、家族财务、劳动合同与薪酬分配；文中涉及组织深水区激励的条目均标注为「老板内部参考种子」，由老板在尝到小切口甜头后自行决定何时启用。
> 2. **尚未经真实企业客户现场端到端实测验证**：本手册全部算例、样例卡与实验阈值均为显式标注的 `[虚构算例 / 合成样例 / 待证伪假设]`，不构成任何收益承诺。作者署名：**FOCH**，采用 [CC BY 4.0](./LICENSE) 协议开源。

---

## 一线第一性原理：外来落地人只抓能赢 80% 的 3 件事

很多企业 AI 落地失败，不是技术不行，而是外来顾问一进门就想帮老板“重构组织、重洗全厂 BOM、重签考核制度”——还没见到效果，老板和老员工先把你当成搅局的麻烦。

本手册把战线严控在**外来角色真正能掌控、也能给老板立竿见影的 3 个支点**：
1. **怎么卖出去（种下种子）**：用老板亲历过的中国本土教训（如 2000 年代 ERP 吃灰、近十年机器换人分化）说人话，不画大饼、不颠覆公司，只切 **1 个低敏感、高烦躁的脏活点**低成本试跑，在老板心里种下一颗可信任的种子。
2. **怎么让员工用起来（零负担不越界）**：主动避开采购、底价审批、家族财务等核心利益雷区；不靠强制打卡，用 **20 张脱敏旧单**把 1 个高频小助手嵌进现有企微/钉钉，做到比员工自己查表更省事、不替人担责。
3. **怎么收回尾款（尺子前置不扯皮）**：Day 0 就和老板对齐极简、肉眼可见的 14 天验收标准（如 20 张旧单红线拦截通过 + 普通员工撤催报后依然自发在用），跑通闭环、体面收尾款，再等种子自然发芽做深合作。

---

## 目录导航

| 模块 | 文件 | 核心用途 |
| :--- | :--- | :--- |
| **真账与回款口径** | [01-triage-and-roi.md](./01-triage-and-roi.md) | **A/B 类及有账/没账分诊 + 真账 ROI 公式**（严格剥离未兑现虚账，帮老板算清小试错账） |
| **可执行算账工具** | [tools/roi_calculator.py](./tools/roi_calculator.py) | **零依赖 Python 3 真账 ROI 计算器**（附 [tests/test_roi_calculator.py](./tests/test_roi_calculator.py) 单元测试） |
| **采矿与旧单倒长** | [02-master-interview-and-skill-card.md](./02-master-interview-and-skill-card.md) | **15 分钟老师傅采矿 + 20 张旧单倒长法 + 空白 Skill 卡**（无标准 BOM 也能快速起步） |
| **满血合成样例** | [examples/sk001_inquiry_demo.md](./examples/sk001_inquiry_demo.md) | **`[合成样例]` 非标包装询盘完整 Skill 卡 + 8 题红线拦截自测集** |
| **14 天三关施工** | [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md) | **签单避雷 → 员工用起来 → 稳收尾款施工表**（文末单列“给老板的深水区参考种子”） |
| **中外本土镜鉴** | [04-historical-analogy-pitfalls.md](./04-historical-analogy-pitfalls.md) | **中国 5 轮企业史 × 欧美镜鉴：开工前 5 道必答检查题**（用本土故事给老板种种子、防画饼） |
| **来源核验台账** | [05-sources-and-verification.md](./05-sources-and-verification.md) | **中外公开来源与样本边界台账**（含中国官方统计、顶级双刊实证与严禁拼接声明） |
| **业务管 AI 协议** | [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) | **非科班业务负责人 AI 协作与双盲验收协议**（前置脱敏 + 先问清单 + 盲出/审稿分步 + 验收回执） |

---

## 快速体验：30 秒本地跑通真账 ROI 计算器

纯 Python 3 标准库，零外部依赖、老电脑拔网线即可运行：

```bash
# 运行内置 A 类虚构算例（缺带宽/多接单口径）
python3 tools/roi_calculator.py --demo a

# 运行内置 B 类虚构算例（需求封顶/减返工口径，现金项严格剥离未兑现产出）
python3 tools/roi_calculator.py --demo b

# 运行全部单元测试
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

---

## 中小企业老板最常问的 5 个问题（FAQ）

**1. 30 人的传统中小企业，连 ERP 都没跑顺，现在能上 AI 吗？**
能，但绝不是“先花半年清全厂主数据、重改全部流程”。只抽 1 个低敏感高频痛点（如杂乱询盘缺项检查），拿最近 20 张脱敏旧单倒长出 1 张核对卡，14 天跑通一个小闭环再谈下一步，不颠覆公司现有运转。

**2. 员工每天省下 1 小时，能算成公司多赚了钱吗？**
不能。如果公司本身需求已饱和（B 类企业），员工省下的 1 小时既没多接单也没减工资，就不等于现金利润。B 类企业现金口径只认相对基线实降的返工赔付，未兑现的间接效率绝不吹成现金盈利（详见 [01-triage-and-roi.md](./01-triage-and-roi.md)）。

**3. 当年上 ERP 员工阳奉阴违，怎么保证这次 AI 员工真愿意用？**
三条一线土办法：① 首切口避开采购、定价等敏感权力区，不让关键人觉得“来查我”；② 把按钮嵌进员工原本在用的企微/钉钉里，做得比手查资料更顺手；③ 不考 Token 打卡、只看撤掉催报后员工还会不会自己回来点（详见 [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md)）。

**4. 把客户聊天记录、报价单喂给 AI，会不会泄密或乱承诺吃罚单？**
直接整段粘贴公网 AI 风险极高。必须在 Day 0 建立**输入前强制脱敏与可外发字段白名单**（剔除姓名、手机号、门牌地址、底价），工资表与财务底账物理隔离，且仅生成草稿由业务员复核发出（见 [02](./02-master-interview-and-skill-card.md) 与 [03](./03-day0-to-day14-execution.md)）。

**5. 老板不懂代码，怎么防 AI 胡说八道或外来服务商画大饼？**
用 [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) 的 5 条硬约束管住 AI，同时在 Day 0 把 14 天交付验收尺子写在一页纸上——看得见、测得出再结尾款。
