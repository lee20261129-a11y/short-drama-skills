# External skill provenance

## mojomast/open-higgsfield-skills
- Source: https://github.com/mojomast/open-higgsfield-skills
- Pinned revision: 5a1a2d492540d349a2d84d413e4b71f88aa94519 (2026-10-30)
- Selected folders: comfyui-preflight, still-qa, shot-qc only; not the full 37-skill pack.
- Code/text license: MIT; full copy in licenses/open-higgsfield-skills-LICENSE.txt.
- No model weights or third-party node packs are included. still-qa needs a user-provided VLM endpoint; shot-qc needs ffmpeg and ffprobe. QC thresholds are initial heuristics and require calibration on this team's outputs.

## Comfy-Org/comfy-skills
- Source: https://github.com/Comfy-Org/comfy-skills
- Pinned revision: 919ca17db5f3782353118bf2b96ddeb93ca70c0a (2026-12-16)
- Selected file: claude-code-local/commands/generate-video.md, copied as a reference only. It is a local ComfyUI MCP procedure, not a standalone Agent Skill. Integrate it only when the matching Comfy-Org MCP tools are connected.
- License: MIT; full copy in licenses/comfy-skills-LICENSE.txt.

## Scope and restrictions
The upstream MIT licenses cover repository text/code, not model weights, user media, or independently installed custom nodes. Check model and node licenses separately before commercial use. No upstream workflow weights are bundled.
