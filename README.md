# 中国中小企业（15–100 人）AI 增能落地参考手册（`v0.2.1` 框架稿）

> **核心总摘要**：面向 15–100 人传统民企的 AI 增能落地参考手册，主张**「增长不增编 × 编外学徒制」**：AI 打初稿，人拍板，不拿裁员当卖点。教训取自中国五轮企业史；打法守外来顾问的本分：不动老板的权和制度，只切一个小活，卖得出去、员工用得起来、尾款收得回来。作者非科班，8 年高客单销售与培训，靠多脑双盲挑错、程序算账、真人拍板验收。
>
> **English Summary**: *An open Chinese AI adoption playbook (`v0.2.1` draft, CC BY 4.0) for 15–100 person traditional SMBs: grow before adding headcount, with AI as the apprentice and people making the final call. It draws on five waves of Chinese enterprise history, stays within an external advisor's boundary by shipping one small job that sells, gets used, and gets paid for, and is verified via cross-model blind review, deterministic ROI math, and human sign-off.*

> ⚠️ **版本与边界声明（v0.2.1 必读）**：
> 1. **尚属框架参考稿，未经真实企业客户现场端到端实测验证**：文中算例、样例卡与实验阈值均为显式标注的 `[虚构算例 / 合成样例 / 待证伪假设]`，不构成收益承诺；「不换人 → 员工肯用 → 尾款好收」的因果链亦属待一线实测验证的假设。
> 2. **两大口径边界**：① **「增长不增编」按客户分流**——A 类缺带宽企业先不加人多接单，B 类订单封顶企业只算少返工、少赔付；② **「增能非替代」是我们的接活原则与播撒在老板心里的长线种子**，而非外来顾问替老板承诺永不裁员或越权修改劳动合同与薪酬制度。
> 3. 作者署名：**FOCH**，采用 [CC BY 4.0](./LICENSE) 协议开源（保留署名即可自由商用与改写）。

---

## 一根贯通全库的总主轴（四层不打架）

> **因为不拿 AI 换人（只当编外学徒），员工才肯真用；员工真用且下游不返工，尾款才好收；尾款稳稳收到，老板才会真正信下“增长不增编”这颗种子。**

| 层级 | 回答什么 | 核心落脚点 |
| :--- | :--- | :--- |
| **1. 战略初心（种什么种子）** | 凭什么这么做？ | **「增长不增编 × 编外学徒制」**：让 AI 给一线打草稿、查缺项，人握最终拍板权；不靠裁员制造全员对抗，在老板心里种下“AI 帮人多赚钱/少赔钱”的长线种子。 |
| **2. 本土依据（为什么站得住）** | 凭什么相信？ | **中国五轮企业史（1895–2026）+ 欧美镜鉴**：近代机纱配手织、国企改制、ERP 潮、机器换人、当前数智化——用老板亲历过的教训讲透“谁受损、谁多干活、订单有没有增量”（诚实标注原表与抽样缺口）。 |
| **3. 一线打法（外来顾问三关）** | 前 14 天怎么做？ | **守外来顾问本分，不颠覆公司原制度**：首切口避开采购/底价/家族财务；用 20 张脱敏旧单拆成“12–14 归纳 + 6–8 独立留出盲测”跑通 1 个小活 → 普通班组独立验真（救场记账 + 下游返工核验）→ 撤催报验自然回头率 → 按约稳收尾款（注：做好这三关即赢下大部分胜局，属作者一线经验判断，非统计结论）。 |
| **4. 验收与背书（凭什么不是嘴炮）** | 拿什么证明？ | **非科班 8 年高客单销售/培训实战视角 + 多脑双盲挑错协议（[06](./06-business-owner-ai-protocol.md)）+ 零依赖 Python 确定性算账脚本（10/10 单测）+ 真人签回执**。 |

---

## 目录导航

| 层级 | 文件 | 核心用途 |
| :--- | :--- | :--- |
| **算账分诊** | [01-triage-and-roi.md](./01-triage-and-roi.md) | **A/B 类（增长不增编 vs 减损稳质）× 有账/没账分诊 + 真账 ROI 公式** |
| **确定性工具** | [tools/roi_calculator.py](./tools/roi_calculator.py) | **零依赖 Python 3 真账 ROI 计算器**（附 [tests/test_roi_calculator.py](./tests/test_roi_calculator.py) 10 项单测） |
| **采矿与旧单** | [02-master-interview-and-skill-card.md](./02-master-interview-and-skill-card.md) | **15 分钟老师傅采矿 + 20 张旧单倒长法（归纳/盲测分离）+ 空白 Skill 卡** |
| **满血样例** | [examples/sk001_inquiry_demo.md](./examples/sk001_inquiry_demo.md) | **`[合成样例]` 非标包装询盘完整 Skill 卡 + 8 题红线拦截自测集** |
| **14 天三关** | [03-day0-to-day14-execution.md](./03-day0-to-day14-execution.md) | **签单避雷 → 普通班组真用起来 → 按约收尾款**（附给老板的深水区参考种子） |
| **本土镜鉴** | [04-historical-analogy-pitfalls.md](./04-historical-analogy-pitfalls.md) | **中国 5 轮企业史 × 欧美镜鉴：开工前 5 道必答检查题** |
| **来源核验** | [05-sources-and-verification.md](./05-sources-and-verification.md) | **中外公开来源与样本边界台账**（明确标注证据缺口，严禁跨源拼接） |
| **多脑验收** | [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) | **非科班业务负责人 AI 协作与双盲验收协议**（含本手册公开纠错实录与验收回执） |

---

## 快速体验：30 秒本地跑通真账 ROI 计算器

纯 Python 3 标准库，零外部依赖、老电脑拔网线即可运行：

```bash
# 运行内置 A 类虚构算例（增长不增编：多接单口径）
python3 tools/roi_calculator.py --demo a

# 运行内置 B 类虚构算例（需求封顶：减返工口径，现金项严格剥离未兑现产出）
python3 tools/roi_calculator.py --demo b

# 运行全部 10 项单元测试
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

---

## 中小企业老板最常问的 5 个问题（FAQ）

**1. 为什么这套手册只聚焦 15–100 人传统中小企业，而不讲大厂数仓和模型微调？**
GitHub 上已有大厂研发赋能手册（如 `github/ai-adoption-playbook`）和全栈工程师指南；但 15–100 人传统民企没算法团队、现金流敏感、靠老师傅口口相传运转。本手册专注补齐“无程序员、低阻力迈出 14 天第一步”这块轻量拼图。

**2. 员工每天省下 1 小时，能算成公司多赚了钱吗？**
不能。A 类（缺带宽）才讲「增长不增编」多接合格单；B 类（需求已饱和）员工省下的碎片时间既没多接单也没减工资，现金口径只认相对基线实降的返工赔付，未兑现的间接产出绝不吹成现金利润（见 [01](./01-triage-and-roi.md)）。

**3. 当年上 ERP 员工阳奉阴违，怎么保证这次 AI 员工真愿意用？**
核心是不拿 AI 换人、不碰敏感权力区：① 把 AI 定位为替一线挡烦人初筛活的“编外学徒”，拍板权留给人；② 首切口避开采购、底价与家族财务；③ 把一键入口嵌进现有企微/钉钉，不考 Token 打卡，看撤催报后的自然回头率与下游零返工（见 [03](./03-day0-to-day14-execution.md)）。

**4. 把客户聊天记录、报价单喂给 AI，会不会泄密或乱承诺吃罚单？**
直接整段粘贴公网 AI 风险极高。必须在 Day 0 建立**输入前强制脱敏与可外发字段白名单**（剔除姓名、手机号、门牌地址、底价），工资表与财务底账物理隔离，且仅生成草稿由业务员复核发出（见 [02](./02-master-interview-and-skill-card.md) 与 [03](./03-day0-to-day14-execution.md)）。

**5. 不懂代码的老板或顾问，怎么防 AI 胡说八道、顺着自己拍马屁？**
用 [06-business-owner-ai-protocol.md](./06-business-owner-ai-protocol.md) 的 5 条硬约束：输入先脱敏、7 类高危先问人、查无实据答「根据现有资料无法确认」、重要决策走跨厂商双盲挑错 + 确定性代码算账 + 交付强拆「已实测 / 未实测」由真人签回执。
