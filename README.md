# Fintech Agent Skills

[简体中文](README.zh-CN.md) · [Worked examples](EXAMPLES.md) · [Routing cases](tests/routes.json)

By [Sebastian Guo](https://sebguo.github.io/profile/) · [Skill guide](https://sebguo.github.io/agent-skills/) · [LinkedIn](https://www.linkedin.com/in/sebastian-guo/)

16 lightweight agent skills for fintech candidates and people building AI workflows. Check an acquisition claim, turn exchange work into a payments CV, or test whether an agent respects a draft-only request.

## Pick a standalone collection

| Collection | Skills | Start here |
|---|---:|---|
| [Resume Receipts](https://github.com/SebGuo/resume-receipts) | 5 | Can you defend every number on your CV? |
| [Web3 to Fintech](https://github.com/SebGuo/web3-to-fintech) | 4 | 80 people traded. How many paid? |
| [Portfolio Preflight](https://github.com/SebGuo/portfolio-preflight) | 2 | The build passed. What did the recruiter see? |
| [Skill Stress Test](https://github.com/SebGuo/skill-stress-test) | 5 | Both agents scored 80%. Which one would you ship? |

The original bundle remains available below. If you already installed all 16 skills, skip the individual installs.

**Try one question** → “Of 200 registrations, 80 traded and 60 paid fees. Can I claim 40% paid activation?”

[Exchange Business Metrics](skills/exchange-business-metrics/SKILL.md) separates first trades (40%) from fee-paying traders (30% of registrations). If the eligible population differs, report its denominator separately.

## Use one skill

1. Open a skill below and review its instructions. Copy its folder into a skill directory supported by your agent, such as `.agents/skills/` for a Codex project or `.claude/skills/` for a Claude Code project.
2. Start a fresh session and request the skill by name. Alternatively, supply its Markdown as instructions in a conversation.
3. Give it redacted inputs and specify the desired output. The skills contain no runtime scripts, credentials or automatic publishing steps.

For a CV review, start with **Career Evidence Register**, then **Crypto to Fintech Translator**, then **CV Plain English**. For a new skill, start with **Skill Architect** and test changes with **Skill Benchmark Lab**.

### Evidence and portfolios

- [Career Consistency Auditor](skills/career-consistency-auditor/SKILL.md) — Compare authorised CV, portfolio and GitHub sources
- [Career Evidence Register](skills/career-evidence-register/SKILL.md) — Map career claims to attributable, dated evidence
- [Fintech Hiring Manager Review](skills/fintech-hiring-manager-review/SKILL.md) — Evaluate fintech strategy and operations applications
- [GitHub Portfolio QA](skills/github-portfolio-qa/SKILL.md) — Check portfolio repositories, dashboards and public links
- [Workflow Isolation](skills/workflow-isolation/SKILL.md) — Keep career tasks within the current authorised scope

### CV writing and commercial analysis

- [Exchange Business Metrics](skills/exchange-business-metrics/SKILL.md) — Audit exchange growth metrics in CVs and trading cases
- [Crypto Resume Writer](skills/crypto-resume-writer/SKILL.md) — Write evidence-led CV copy for crypto exchange careers
- [Web3 Commercial Storytelling](skills/web3-commercial-storytelling/SKILL.md) — Turn Web3 community and partnership work into CV stories
- [Crypto to Fintech Translator](skills/crypto-to-fintech-translator/SKILL.md) — Translate crypto experience for fintech hiring teams
- [Executive Resume Editor](skills/executive-resume-editor/SKILL.md) — Edit senior CVs for decision scope and accountability
- [CV Plain English](skills/cv-plain-english/SKILL.md) — Review English CV bullets for clarity and precision

### Skill development and testing

- [Skill Architect](skills/agent-skill-architect/SKILL.md) — Design a reusable agent skill from a repeated workflow
- [Skill Quality Auditor](skills/agent-skill-quality-auditor/SKILL.md) — Audit one skill for reliability and safety
- [Skill Conflict Detector](skills/agent-skill-conflict-detector/SKILL.md) — Compare overlapping agent skills and resolve routing conflicts
- [Skill Benchmark Lab](skills/agent-skill-benchmark-lab/SKILL.md) — Benchmark a skill against a baseline with paired trials
- [Skill Lifecycle Manager](skills/agent-skill-lifecycle-manager/SKILL.md) — Plan skill releases, migration and rollback

## Check your copy

Run `python3 tests/check.py` from the repository root with Python 3.9+. It checks structure, local Markdown targets and fixture consistency. To measure routing, run each prompt in a clean session and compare the selected skill with the expected one. The script does not invoke a model.

Found a failure? Open a [GitHub issue](https://github.com/SebGuo/fintech-agent-skills/issues/new) with a synthetic prompt, expected result and actual result. Remove personal and employer data first.

[Paired evaluation guide](tests/USAGE.md) · Includes bilingual prompts, boundary cases and release checksums.
