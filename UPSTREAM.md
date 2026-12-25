# 上游来源

- 项目：`zenstory-ai/drama-skills`
- 仓库：https://github.com/zenstory-ai/drama-skills
- 版本：v0.14.3
- 上游提交：`745075395ed19b2e9ba354851b62876a2eda9e0d`
- 提交时间：2026-12-24T19:11:47Z
- 许可：MIT（Copyright (c) 2026 drama-skills contributors）

## 本仓库做的改动

1. 将上游 `skills/` 下的 12 个技能目录复制到 `.agents/skills/`，让 Codex 及其他按 Agent Skills 规范读取 `.agents/skills/` 的工具可以直接发现。
2. 新增中文 `README.md`、`AGENTS.md` 和本文件。
3. 保留上游 `LICENSE`。
4. 未修改任何上游 `SKILL.md`、`references/`、`scripts/` 内容。

## 上游 README 里的原始安装方式

上游支持 `npx` 安装，也支持把单个技能目录手动软链到 Codex / Claude Code / Antigravity 的技能目录。需要更新时按上游仓库最新说明重跑安装即可。