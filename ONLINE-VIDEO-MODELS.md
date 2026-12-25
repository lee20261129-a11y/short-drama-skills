# 线上视频模型提示词索引

这个技能库不只服务本地 H3。`short-drama-video-prompts` 已经带了线上模型的提示词参考；写哪家，就先读对应的那份，不要混用格式。

入口：`.agents/skills/short-drama-video-prompts/SKILL.md`

| 模型 / 平台 | 先读这份参考 |
|---|---|
| MiniMax H3 | `.agents/skills/short-drama-video-prompts/references/minimax-h3.md` |
| Seedance 2.0 | `.../references/seedance-2.0.md` |
| Seedance 2.5 | `.../references/seedance-2.5.md` |
| Seedance 2.6 | `.../references/seedance-2.6.md` |
| Kling 4.0 | `.../references/kling-4.0.md` |
| Kling 4.5 Preview | `.../references/kling-4.5-preview.md` |
| Wan 3.0 | `.../references/wan-3.0.md` |
| HappyWan | `.../references/happywan.md` |
| Magi-2 | `.../references/magi-2.md` |
| 还没定模型 / 通用档 | `.../references/model-and-delivery-profiles.md`、`video-prompt-guide.md` |

## 统一用法

1. **先用分镜定镜头**：`short-drama-storyboard` 出每镜的时长、起止状态、首帧/参考图和走位。
2. **再按模型写提示词**：`short-drama-video-prompts` 先选模型档，再读对应 `references/<model>.md`；不要拿 H3 的写法硬套 Kling 或 Seedance。
3. **连戏与声音**：运镜/声音连续性看 `camera-audio-continuity.md`；台词时长和动作时间看 `performance-action-timing.md`。
4. **审稿**：出片前用 `short-drama-review` 查连戏、景别、动作落点与提示词是否对得上分镜。

## 镜头反推怎么接

- 想拆别人的成片：先用 `.agents/skills/shot-language-404/SKILL.md` 提取镜头语言表（时长、景别、运镜、机位、走位、光线、可复用提示词）。
- 想整剧对标/反推剧本：用 `.agents/skills/short-drama-breakdown/SKILL.md`（可测集长、镜长、对白密度、留钩节奏，支持反推标准剧本和制作文档）。
- 反推完要写新提示词时：把镜头语言表交给 `short-drama-video-prompts`，按目标线上模型改写。

## 原则

- 不贪多：一个任务只读一个主技能 + 对应模型参考，避免上下文被无关模型规范撑爆。
- 不编造模型能力：参考文件里没写的参数、时长限制、参考图规则，不凭印象补。
- 线上模型更新快，遇到新版本先让用户确认是否要新增 `references/<model>.md`，再动手改技能。