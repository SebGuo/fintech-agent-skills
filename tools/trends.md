# Skill Trends

[Dashboard](https://sebguo.github.io/agent-skills/trends/) · [Source code](trends.py) · [Raw inputs](https://github.com/LinklyAI/best-skills/tree/main/data)

Compare the same published skill across UTC snapshots with Python 3.9+. Run from the repository root. No credentials, scheduled jobs, installs or remote writes. The output is replaced only after validation. Use a fresh output path to keep older observations.

```sh
python3 tools/trends.py 2026-12-19 2026-12-25 2026-12-26 --reference mattpocock/skills/grill-me --reference anthropics/skills/skill-creator --reference coreyhaines31/marketingskills/seo-audit --out report.json
python3 tools/test_trends.py
```

Pass `--data path/to/best-skills/data` to use an offline checkout. The three required tables per date are raw/skills-sh.csv, rankings/best-100.csv and rankings/social-buzz.csv. A failed source, duplicate key or malformed count stops the run. The report can be loaded into the dashboard locally with **Open report**. Keep the separately dated listing audit distinct from trend observations.

## Counting rules

- Every series is keyed by owner, repository and skill. The bundle and standalone listings stay separate. Never sum their installs as people. Same-name skills from other owners are not matches.
- Installs and rank use the all-time skills.sh sample only. Lower rank is better. A negative rank delta indicates improvement. Best 100 is a separate composite list. Only a directly listed representative gets a position.
- Mentions use GitHub references in the source’s rolling seven-day social table. Ambiguous shared names are suppressed. Do not sum overlapping windows. Mentions do not establish citations.
- For AI citations supply `--citations observations.csv` with header `date,key,panel,verified,observed`. Record one aggregate per day and exact skill. Count each observed answer at most once if an inspected link supports its claim and identifies the target. Exclude blocked attempts. Use the same anonymous panel ID only for matching prompts, engines, locales and modes. A different panel or denominator suppresses the delta. Never include private prompts or personal records.
- Missing observations stay null. Directory misses, absence from a sampled leaderboard and unavailable engines do not establish zero adoption.

## Distribution

Run `python3 tools/package_skills.py path/to/new-directory` to produce one checked ZIP per skill, with SKILL.md at its root, plus a manifest. This does not sign in, accept licences or publish anything.

## Attribution

Data from [Best Skills](https://github.com/LinklyAI/best-skills) by [@BlueeonY](https://x.com/BlueeonY) — [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Derived subsets and differences calculated here. Platform sources include [skills.sh](https://www.skills.sh), [ClawHub](https://clawhub.ai), [Tencent SkillHub](https://skillhub.cn), [GitHub](https://github.com), [X](https://x.com), [Hacker News](https://news.ycombinator.com) and [Bluesky](https://bsky.app). See the [upstream methodology](https://github.com/LinklyAI/best-skills/blob/main/docs/methodology.md) for coverage and scoring.
