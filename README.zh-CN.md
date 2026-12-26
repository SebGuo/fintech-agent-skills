# 金融科技求职与智能体技能库

[English](README.md) · [完整示例](EXAMPLES.md) · [测试用例](tests/routes.json)

[Sebastian Guo](https://sebguo.github.io/zh/) 编写 · [技能目录与示例](https://sebguo.github.io/agent-skills/) · [LinkedIn](https://www.linkedin.com/in/sebastian-guo/)

16 项独立技能，覆盖简历证据核查、交易所经验表达、作品集审查和技能开发。可以只选一项使用。

## 按需获取独立技能包

| 技能包 | 数量 | 先试一个问题 |
|---|---:|---|
| [Resume Receipts](https://github.com/SebGuo/resume-receipts/blob/main/README.zh-CN.md) | 5 | 简历上的每个数字，你都能解释清楚吗？ |
| [Web3 to Fintech](https://github.com/SebGuo/web3-to-fintech/blob/main/README.zh-CN.md) | 4 | 80 人交易，有多少人真正付了手续费？ |
| [Portfolio Preflight](https://github.com/SebGuo/portfolio-preflight/blob/main/README.zh-CN.md) | 2 | 构建通过了，招聘方看到的是哪一版？ |
| [Skill Stress Test](https://github.com/SebGuo/skill-stress-test/blob/main/README.zh-CN.md) | 5 | 两个版本都拿了 80%，该发布哪个？ |

原版完整套装保留在下方。已安装全套的用户无需重复安装。

**示例**　200 人注册，80 人交易，60 人支付手续费。能写成 40% 付费激活吗？

以全部注册者为分母，首次交易率为 40%，付费交易者占比为 30%。如果有资格限制，需要另列合资格人数。

## 使用方法

把对应文件夹复制到智能体支持的技能目录，例如 Codex 项目的 `.agents/skills/` 或 Claude Code 项目的 `.claude/skills/`。新开会话，按名称调用。也可在对话中提供对应的 Markdown 指令。示例均可用脱敏数据重现。

投递支付或银行岗位时，先查证据，再转换行业术语，最后精简英文。开发技能时，先定义输入和验收条件，再用同一批样本对比版本。

### 证据与作品集

- [Career Consistency Auditor](skills/career-consistency-auditor/SKILL.md) — 比对简历、个人站和 GitHub 的职称与数字
- [Career Evidence Register](skills/career-evidence-register/SKILL.md) — 追溯简历成果的数据来源和时间范围
- [Fintech Hiring Manager Review](skills/fintech-hiring-manager-review/SKILL.md) — 按金融科技岗位要求审阅候选人的证据
- [GitHub Portfolio QA](skills/github-portfolio-qa/SKILL.md) — 核查作品集链接、构建记录和线上看板
- [Workflow Isolation](skills/workflow-isolation/SKILL.md) — 隔离不同项目的授权和取消指令

### 简历与商业表达

- [Exchange Business Metrics](skills/exchange-business-metrics/SKILL.md) — 核实付费首单、获客成本和召回收益
- [Crypto Resume Writer](skills/crypto-resume-writer/SKILL.md) — 撰写交易所增长和产品运营经历
- [Web3 Commercial Storytelling](skills/web3-commercial-storytelling/SKILL.md) — 用案例讲清社区活动带来的商业结果
- [Crypto to Fintech Translator](skills/crypto-to-fintech-translator/SKILL.md) — 把交易所经验改写成支付与银行岗位能读懂的语言
- [Executive Resume Editor](skills/executive-resume-editor/SKILL.md) — 区分决策权、预算权和协作责任
- [CV Plain English](skills/cv-plain-english/SKILL.md) — 精简英文简历并保留事实限定

### 技能开发与测试

- [Skill Architect](skills/agent-skill-architect/SKILL.md) — 把重复任务设计成可测试的技能
- [Skill Quality Auditor](skills/agent-skill-quality-auditor/SKILL.md) — 审查单个技能的依赖、安全性和可验证性
- [Skill Conflict Detector](skills/agent-skill-conflict-detector/SKILL.md) — 处理技能之间的触发冲突
- [Skill Benchmark Lab](skills/agent-skill-benchmark-lab/SKILL.md) — 用配对样本比较两个版本的表现
- [Skill Lifecycle Manager](skills/agent-skill-lifecycle-manager/SKILL.md) — 规划版本升级、兼容迁移与回滚

## 测试与反馈

在仓库根目录运行 `python3 tests/check.py`，使用 Python 3.9 或以上版本。脚本检查结构、相对链接和用例一致性。实际触发效果需在独立会话中逐条测试。欢迎用脱敏样例[报告问题](https://github.com/SebGuo/fintech-agent-skills/issues/new)。

[配对评测说明](tests/USAGE.md) · 含中英文测试、边界案例及版本校验。
