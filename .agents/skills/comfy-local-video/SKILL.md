---
name: comfy-local-video
description: Route and execute video generation, editing or extension through a connected local ComfyUI MCP server; distinguishes local open-weight workflows from paid partner/API routes and validates workflows before execution.
license: MIT
---

# Local ComfyUI video workflow

This entry adapts Comfy-Org's local ComfyUI video procedure. Read [references/generate-video.md](references/generate-video.md) before acting.

## Prerequisite

Requires a Comfy-Org local ComfyUI MCP connection exposing server/hardware inspection, template and node search, workflow validation/execution, and job polling. If those tools are unavailable, do not claim to execute a render; provide a manual workflow handoff instead.

## Rules

- Use `short-drama-storyboard` and `short-drama-video-prompts` for creative shot design and model-specific prompt authoring. This skill only handles workflow discovery, validation, execution and job management.
- For a named model family, discover both local open-weight templates and partner/API routes. Never silently route to a paid partner.
- Inspect the live ComfyUI hardware and validate the exact graph that will run. A clean template default does not validate a graph after model-slot overrides.
- Ask for explicit spend approval before submitting partner/API jobs. Local OSS generation still consumes local GPU time.
- Poll long-running jobs and report actual output paths/errors. Never claim success until the server reports completion.
