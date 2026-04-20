# Credits

This repository stands on the shoulders of three excellent open-source projects. None of them are bundled here — the two Claude Code skills are referenced via install command, and the catalog data is re-parsed from upstream.

---

## Primary skills (referenced, not bundled)

### [arvindrk/extract-design-system](https://github.com/arvindrk/extract-design-system)

**Author:** [arvindrk](https://github.com/arvindrk) · **License:** MIT · **Install:** `npx skills add arvindrk/extract-design-system@extract-design-system`

A Claude Code skill that extracts design primitives (tokens, type scales, color scales, spacing) from a public website and generates starter token files for a new project. The "how to extract" half of the stack.

### [wshobson/agents — design-system-patterns](https://github.com/wshobson/agents)

**Author:** [Seth Hobson (wshobson)](https://github.com/wshobson) · **License:** MIT · **Install:** `npx skills add wshobson/agents@design-system-patterns`

A Claude Code skill covering design tokens, theming infrastructure (including React theme providers, dark-mode patterns), variant systems with CVA, token pipelines with Style Dictionary, and component architecture patterns. The "how to build" half of the stack.

---

## Catalog data source (skill #3)

### [alexpate/awesome-design-systems](https://github.com/alexpate/awesome-design-systems)

**Author:** [Alex Pate (alexpate)](https://github.com/alexpate) · **License:** [Unlicense](https://unlicense.org/) (public domain)

The list of 185 design systems and their feature-flag metadata (Components · Voice & Tone · Designers Kit · Source code) is a derivative work of this curated repo. The skill in this repo re-parses the upstream README on demand so updates can be pulled back in with `tools/parse.py`.

Every design system listed in the catalog is the property of its respective owner. Consult each system's own license before using its code, tokens, or assets.

---

## Workflow source (skill #4)

### [Viktor Oddy (@viktoroddy) — X post 2045492112054165813](https://x.com/viktoroddy/status/2045492112054165813)

**Author:** [Viktor Oddy (@viktoroddy on X)](https://x.com/viktoroddy)

The `animated-landing-workflow` skill encodes a 6-stage pipeline originally described by Viktor Oddy shortly after Anthropic launched Claude Design on 2026-04-17. The tool list, role of each tool, and handoff pattern are his — this skill is a structured, machine-readable write-up of his tutorial for AI coding agents.

**When teaching this workflow to others, credit Viktor Oddy.** Link back to the original X post.

---

## Tools orchestrated by skill #4 (referenced, not bundled)

The `animated-landing-workflow` skill names these tools as steps in its pipeline. None of them are bundled or redistributed — they are referenced by URL and role only. Each tool remains the property of its vendor and is subject to its own terms of service.

- **[Claude Design](https://claude.ai/design)** — Anthropic Labs. Launched 2026-04-17, powered by Claude Opus 4.7. Entry point of the workflow; the orchestrator. See [launch announcement](https://www.anthropic.com/news/claude-design-anthropic-labs).
- **[motionsites.ai](https://motionsites.ai)** — animated background library.
- **[higgsfield.io](https://higgsfield.io)** — AI-driven animation previews. Kling 3 is a commonly-cited alternative.
- **[Dribbble](https://dribbble.com)** — component-level design references.
- **[shots.so](https://shots.so)** — browser-based video editor / showcase templates.
- **[land-book](https://land-book.com)** — curated gallery of landing pages.

If any of these tools are useful to you, visit them and consider supporting the teams that build them.

---

## This repository

**Author of the `awesome-design-systems` and `animated-landing-workflow` Claude Code skills (SKILL.md files, reference files, build tools, pipeline write-up):** [pato-gonzalez](https://github.com/pato-gonzalez), 2026.

This project is a "common good" for the AI-coding-agent community. If it helps you, please:

1. Star the upstream skill repos (arvindrk, wshobson, alexpate) linked above.
2. Credit Viktor Oddy when teaching the animated-landing workflow.
3. Star this repo.
4. Send a PR if you want to add categories, fix links, add new workflow stages, or improve any SKILL.md.

---

## Acknowledgements

- The [skills.sh](https://skills.sh) ecosystem and the `skills` CLI, which makes cross-agent skill distribution frictionless.
- The 185 design-system teams who publish their work openly — without them, the catalog skill would be empty.
- Anthropic Labs, for shipping Claude Design and enabling the orchestrator half of the animated-landing workflow.
- Every independent tool builder in the `animated-landing-workflow` toolchain — motionsites, higgsfield, shots.so, land-book — and the Dribbble community.
