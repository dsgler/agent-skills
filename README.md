# agent-skills

Personal collection of reusable AI agent skills compatible with the [`skills`](https://skills.sh/) CLI.

## Included Skills

| Skill | Description |
| --- | --- |
| [`presentation-master`](skills/presentation-master/SKILL.md) | Design and build minimalist, conference- and competition-grade presentations (`.pptx`, `.html` slides, interactive web canvases, Typst/Slidev, and dual-purpose illustrated Markdown guides/scripts). |
| [`human-writing`](skills/human-writing/SKILL.md) | Write and edit natural, human-sounding, low-cognitive-load prose, technical docs, academic/fieldwork reports, and product copy without AI clichés or formulaic paragraph structures. |

## Install

Install all skills in this repository:

```bash
npx skills add dsgler/agent-skills
```

Or install a single skill:

```bash
npx skills add dsgler/agent-skills@presentation-master
npx skills add dsgler/agent-skills@human-writing
```

Add `-g -y` to install globally without prompts:

```bash
npx skills add dsgler/agent-skills -g -y
```
