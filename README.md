# 短剧制作技能库（外部成熟技能）

这个仓库**不放我自己写的剧本草稿**，只放别人已经打磨好的短剧制作技能和提示词，专门给 ChatGPT / Codex / 其他支持 Agent Skills 的工具调用。

当前引进的是 **[zenstory-ai/drama-skills](https://github.com/zenstory-ai/drama-skills)**（MIT 许可，v0.14.3，2026-12-24 版本），共 12 个技能。

## 里面有什么

| 技能 | 用途 |
|---|---|
| `short-drama` | 总路由：项目初始化、制作形态选择、视觉定调、进度与交付打包 |
| `short-drama-develop` | 从点子 / 梗概 / 已拆解材料做故事设定、导演阐述、分集大纲 |
| `short-drama-write` | 写 / 改单集剧本、续写下一集、去 AI 味润色 |
| `short-drama-assets` | 拆人物、造型、场景、道具、声线，维护跨场连戏锁 |
| `short-drama-storyboard` | 把剧本拆成分镜、镜头表、调度与首尾帧提示词 |
| `short-drama-image-prompts` | 写角色 / 场景 / 道具的图片提示词 |
| `short-drama-video-prompts` | 写视频提示词；含 MiniMax H3、Seedance 2.0/2.5/2.6、Kling 4.0/4.5、Wan 等模型规范 |
| `short-drama-review` | 独立审稿：剧本、分镜、提示词、连戏、成片问题检查 |
| `short-drama-breakdown` | 拆解对标短剧成片，反推剧本与制作文档 |
| `short-drama-novel-analyze` | 长篇小说 / 连载拆章、改编价值评估与分集候选 |
| `short-drama-edit` | 剪辑单、字幕、响度与成片渲染验收 |
| `short-drama-produce` | 用户确认后按批调用已配置接口做图 / 视频 / 配音 / 配乐 |

## 视频生成与质检补充

新增 4 个工程技能：

- `comfy-local-video`：Comfy-Org 本地 ComfyUI MCP 的视频工作流执行参考；需要对应 MCP 工具连接。
- `comfyui-preflight`：对 ComfyUI API 工作流做节点/权重预检，不会提交任务。
- `still-qa`：通过自托管 VLM 检查关键帧和视频抽帧。
- `shot-qc`：通过 ffmpeg/ffprobe 做视频客观质量检测。阈值需用本项目实际生成样本校准。

新增技能来源与许可记录见 `UPSTREAM-SKILLS.md`。

## 怎么用

### 1. 在 ChatGPT 网页里用

ChatGPT 不会因为仓库里放了文件就自动变成“已安装技能”。在对话里直接点名要它读哪个文件，例如：

> 读取 GitHub 仓库 `lee20261129-a11y/short-drama-skills` 里的 `.agents/skills/short-drama-write/SKILL.md`，按它的流程帮我改 EP14 剧本。

想让它写分镜：

> 读取 `.agents/skills/short-drama-storyboard/SKILL.md`，按里面的分镜规范，把 EP14 这场戏拆成镜头表。

想让它写 H3 视频提示词：

> 读取 `.agents/skills/short-drama-video-prompts/SKILL.md` 和 `references/minimax-h3.md`，按 H3 的格式写这一镜的提示词。

### 2. 在 Codex / 支持 Agent Skills 的环境里用

Codex 会自动从仓库根目录的 `.agents/skills/` 读取技能。直接说：

```text
$short-drama-write 帮我改 EP14 的剧本
$short-drama-storyboard 把这场戏拆成分镜
$short-drama-video-prompts 写一条 MiniMax H3 提示词
```

### 3. 先看哪几个

最常用的是这四个：

- `.agents/skills/short-drama-write/SKILL.md`
- `.agents/skills/short-drama-storyboard/SKILL.md`
- `.agents/skills/short-drama-video-prompts/SKILL.md`
- `.agents/skills/short-drama-review/SKILL.md`

另外补了两个 404 专用入口：

- **拉片 / 镜头反推**：`.agents/skills/shot-language-404/SKILL.md`（默认忽略对白，只拆时长、景别、运镜、机位、走位、光线、可复用提示词）
- **线上视频模型索引**：`ONLINE-VIDEO-MODELS.md`（H3、Seedance 2.0/2.5/2.6、Kling 4.0/4.5、Wan 3.0 等该读哪份参考）

## 和《404室的毛茸茸们》的关系

这个仓库只提供**技能和提示词**。你自己的角色设定、总纲、旧剧本在另一个仓库 `lee20261129-a11y/404-story-studio`，需要时让 ChatGPT 同时读那边作为项目素材即可。

## 来源与许可

- 上游：https://github.com/zenstory-ai/drama-skills
- 版本：v0.14.3（上游 `main` 提交 `745075395ed19b2e9ba354851b62876a2eda9e0d`，2026-12-24）
- 许可：MIT，原版权与许可文本见仓库根目录 `LICENSE`
- 本仓库只做了目录整理，把上游 `skills/` 放到 `.agents/skills/`，方便 Codex 自动识别；技能内容本身未改。