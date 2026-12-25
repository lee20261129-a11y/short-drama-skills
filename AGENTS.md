# AGENTS.md

这个仓库是**外部短剧制作技能库**，不是《404室的毛茸茸们》的剧本资料库。

## 进入仓库后的规则

1. 先看 `README.md` 的技能索引，只打开与当前任务对应的那个 `.agents/skills/<skill-name>/SKILL.md`。
2. 按该 `SKILL.md` 指定的 `references/` 文件按需读取，不要一次把 12 个技能全部读进来。
3. 需要《404室的毛茸茸们》的角色设定、总纲、旧剧本时，去另一个仓库 `lee20261129-a11y/404-story-studio` 读取；不要在本仓库里臆造项目设定。
4. 不修改 `.agents/skills/` 里的上游技能内容；如果要做 404 专属改动，另建一个 `short-drama-404` 之类的派生技能。
5. 引用上游规则时保留 `LICENSE` 和来源说明。

## 常用入口

- 写 / 改剧本：`.agents/skills/short-drama-write/SKILL.md`
- 拆角色 / 道具 / 连戏：`.agents/skills/short-drama-assets/SKILL.md`
- 做分镜：`.agents/skills/short-drama-storyboard/SKILL.md`
- 写图片提示词：`.agents/skills/short-drama-image-prompts/SKILL.md`
- 写视频提示词（含 MiniMax H3）：`.agents/skills/short-drama-video-prompts/SKILL.md`
- 审稿 / 查连戏：`.agents/skills/short-drama-review/SKILL.md`
- 拉片 / 镜头语言反推：`.agents/skills/shot-language-404/SKILL.md`
- 拆解对标成片：`.agents/skills/short-drama-breakdown/SKILL.md`
- 线上视频模型选参考：`ONLINE-VIDEO-MODELS.md`