# English

<p align="center">
  <img src="docs/assets/banner.svg" alt="FlowOS" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square" alt="License"></a>
  <img src="https://img.shields.io/badge/version-0.4.1-1f6feb?style=flat-square" alt="Version">
  <img src="https://img.shields.io/badge/platform-Windows%20x64-6e7681?style=flat-square" alt="Platform">
  <img src="https://img.shields.io/badge/skills-14-8957e5?style=flat-square" alt="Skills">
</p>

**FlowOS turns "how I did it once" into "what it does for me now".**

Most people re-explain themselves to an AI every single day — who they are, what they want, what "good" looks like. FlowOS takes a different route: capture one successful delivery as a **Skill**, then reuse it.

A Skill is a readable spec for the model, a DAG for the engine, and a version history for future you.

> **Huawei ICT Competition 2026 · Innovation Track · Problem 1: AI applications built on Huawei Cloud.**
> Uses CodeArts coding agent for development, with RDS / Redis / SWR / CCE deployment manifests included in `deploy/huawei/`. See [docs/COMPETITION.md](docs/COMPETITION.md) (Chinese).

## Screenshots

| | |
|---|---|
| ![Dashboard](docs/assets/screens/01-dashboard.webp) | ![Skill Factory](docs/assets/screens/02-skill-factory.webp) |
| **Dashboard** — one sentence to start, 23 skills and 15 artifacts in view | **Skill Factory** — three creation modes: describe, learn from materials, reverse-engineer |
| ![Flow Studio](docs/assets/screens/03-flow-studio.webp) | ![Run Center](docs/assets/screens/04-run-center.webp) |
| **Flow Studio** — drag-and-connect canvas with per-node instructions and approvals | **Run Center** — every step's timing, status and final summary on record |
| ![Skill Vault](docs/assets/screens/05-skill-vault.webp) | ![Artifact Vault](docs/assets/screens/06-artifact-vault.webp) |
| **Skill Vault** — workflow structure plus version history, roll back to any release | **Artifact Vault** — 15 artifacts, filterable, exportable in multiple formats |
| ![Evolution Lab](docs/assets/screens/07-evolution-lab.webp) | ![Connect Hub](docs/assets/screens/08-connect-hub.webp) |
| **Evolution Lab** — feedback becomes a proposal, accepted proposals evolve the skill | **Connect Hub** — API base, model ID, masked key, plus app connectors |

All 8 screenshots are captured from the real v0.4.1 desktop build at 1920×1080, dark theme, no retouching (a title band is added below each shot). Full-resolution 2560×1640 PNGs are attached to [Release v0.4.1](https://github.com/kong50/FlowOS/releases/tag/v0.4.1) as `FlowOS-screens-2560.zip`.

## What is in this repo

| Content | Included | License |
|---|---|---|
| 14 skill packs (`skills/`) | ✅ | MIT |
| Skill & workflow spec (`docs/SKILL_SPEC.md`) | ✅ | MIT |
| Architecture, design system, user guide | ✅ | MIT |
| Examples and templates | ✅ | MIT |
| Desktop build | ✅ via Releases | Free to use, no source |
| **Core execution engine, planner, prompt orchestration** | ❌ | Proprietary |

This is an **open ecosystem repo**, not a fully open-source application. The boundary is documented in [NOTICE.md](NOTICE.md) — no fine print, no "open core" marketing.

## Try it

### Desktop build (Windows x64)

1. Open [Releases · v0.4.1](../../releases/latest) and download `FlowOS-0.4.1-windows-x64.exe` from **Assets**
2. Extract to a path **without Chinese characters, spaces, or OneDrive sync**
3. Run `FlowOS.exe`, wait 2–5 seconds

SmartScreen will warn about an unknown publisher — there is no code-signing certificate. Click "More info" → "Run anyway", or verify the SHA-256 published in the release notes.

### Use a skill pack without installing anything

```bash
git clone https://github.com/kong50/FlowOS.git
cat FlowOS/skills/architecture-review-adr/SKILL.md
```

Every skill pack is plain Markdown with YAML front matter. Paste it into any model that accepts a long system prompt.

## Node model

| Type | Purpose | Constraint |
|---|---|---|
| `input` | Injects run input and files | Exactly one per graph |
| `ai` | Calls your OpenAI-compatible endpoint | Without a key, returns a **labelled** local fallback |
| `condition` | Evaluates a small safe operator set | No arbitrary evaluation |
| `code` | Allow-listed text / JSON transforms | No network, no filesystem |
| `loop` | Bounded iteration | Hard cap required |
| `approval` | Blocks until a human decides | Explicit gate |
| `output` | Produces a Markdown artifact | At least one |

Design principle: **rather lose a feature than add an execution path you can't explain.**

## Contributing

Skill packs are the easiest entry point — no TypeScript, no Python, no build step. See [CONTRIBUTING.md](CONTRIBUTING.md) and [examples/my-first-skill](examples/my-first-skill/SKILL.md).

```bash
python scripts/validate_skills.py
```

## Docs

- [Skill spec](docs/SKILL_SPEC.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Install & troubleshooting](docs/INSTALL.md)
- [User guide](docs/USER_GUIDE.md)
- [Design system](docs/DESIGN_SYSTEM.md)
- [FAQ](docs/FAQ.md)

## License

Repository contents: [MIT](LICENSE). Core engine: not included, all rights reserved. See [NOTICE.md](NOTICE.md) and [TRADEMARK.md](TRADEMARK.md).
