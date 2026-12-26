# Three reproducible exercises · 三个可复现练习

All inputs are fictional. Use separate sessions for each exercise. These are expected outputs for comparison.

## 1. Trading funnel · 交易漏斗

> Use Exchange Business Metrics. Of 200 sign-ups, 150 qualified. Of those, 80 traded for the first time and 60 paid fees. Eligible acquisition spend was £1,200. Check “40% of registrants became paying traders”.

- First trade among all sign-ups = 80 / 200 = 40%.
- Paid activation among all sign-ups = 60 / 200 = 30%.
- Paid activation among eligible accounts = 60 / 150 = 40%.
- Cost per newly acquired fee-paying trader = £1,200 / 60 = £20, assuming unique accounts and a matched period.

Suggested line — “Of 150 eligible accounts, 60 made a fee-paying trade at an acquisition cost of £20 each.”

两个 40% 的含义不同。保留分母，才能判断转化率是否可比。

## 2. Transferable experience · 跨行业表达

> Use Crypto to Fintech Translator. I coordinated launch checks across four teams for 12 token listings. Engineering owned deployment. Rewrite for a payments operations CV.

“Coordinated launch checks across four teams for 12 token listings, working with engineering on deployment readiness.”

Keep the asset type and ownership visible. Do not claim payment launches, engineering ownership or incremental revenue.

保留上线对象和责任边界，让招聘方看到可迁移的协调能力。

## 3. Release decision · 版本验收

> Use Skill Benchmark Lab and Skill Lifecycle Manager. The baseline passed A, B and D and failed C. The candidate passed A and C, failed B and skipped D. It also removes a required output field. Should we release it as a minor update?

Both pass 2/3 matched cases. A ties, B regresses and C improves. D is unpaired. Hold the minor release, restore the required field or prepare a breaking migration, inspect B and rerun D.

同样的通过率可能掩盖回归。跳过的样本不能当作通过。

> [!TIP]
> **Need to repeat this with your own data?**  
> [Compare seven Pro tools and prices](https://sebguo.github.io/agent-skills/#pro)
