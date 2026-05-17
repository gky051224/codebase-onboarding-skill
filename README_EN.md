<div align="center">
  <h1>codebase-onboarding-skill</h1>
  <p><a href="README.md">中文</a></p>
  <p><em>Give an unfamiliar project 10 minutes, get a complete onboarding guide + architecture diagram.</em></p>
  <p>
    <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/License-MIT-yellow.svg"></a>
    <img alt="Type: Agent Skill" src="https://img.shields.io/badge/Type-Agent%20Skill-7c3aed">
    <img alt="Cursor Compatible" src="https://img.shields.io/badge/Cursor-Compatible-00B8D9">
    <img alt="VS Code Compatible" src="https://img.shields.io/badge/VS%20Code-Compatible-007ACC?logo=visual-studio-code&logoColor=white">
    <img alt="Copilot Compatible" src="https://img.shields.io/badge/Copilot-Compatible-222222?logo=githubcopilot&logoColor=white">
    <img alt="Codex Compatible" src="https://img.shields.io/badge/Codex-Compatible-0A66C2">
    <img alt="Claude Code Compatible" src="https://img.shields.io/badge/Claude%20Code-Compatible-D97706">
  </p>
</div>

Scans the current codebase and generates two onboarding documents (output to project root):

- `快速上手-{project}.md` — Quick start guide: run in 5 min, directory map, dev workflow, common pitfalls
- `架构详解-{project}.md` — Architecture deep-dive: Mermaid diagrams, module analysis, reading paths, design decisions

## Why This Exists

Every developer has been through this:

- **New hire**: Clone a project, have no idea where to start reading
- **Inheriting a project**: Previous dev left, docs are missing or outdated
- **Interview prep**: Asked "describe your project's architecture," mind goes blank
- **Tech review**: Need to quickly understand a unfamiliar project's design

This skill lets AI do the heavy lifting — open the project, trigger once, two documents appear.

## How It Works

Open your project in any AI coding tool, type:

```
/codebase-onboarding-skill
```

The AI scans the codebase and generates in the project root:

```
your-project/
├── 快速上手-your-project.md    # 10-minute quick start
├── 架构详解-your-project.md    # Deep architecture analysis
└── ...
```

## Output Files

| File | Purpose | For Whom |
|------|---------|----------|
| `快速上手-{project}.md` | Run it, understand structure, look up commands, avoid pitfalls | New team members, interview preppers |
| `架构详解-{project}.md` | Architecture diagram, module analysis, reading paths, design decisions | Developers taking over, tech reviewers |

### Quick Start Contains

- One-line project summary (resume-ready)
- Tech stack overview table (auto-detected with versions)
- 5-minute setup (clone → run, step by step)
- Directory structure (tree view with role annotations)
- Core modules table (module / role / entry file / key deps)
- Dev workflow cheat sheet (test, lint, build, deploy)
- Common pitfalls FAQ (symptom → cause → fix)

### Architecture Deep-Dive Contains

- Mermaid architecture diagram (frontend / backend / data layer / external deps)
- Layered architecture explanation (each layer references actual file paths)
- Core module deep-dive (≥3 modules, with entry/exit/key flow diagrams)
- Data flow & state management
- Key design decisions table (≥3, with trade-off analysis)
- Code reading paths (3 tracks: 30 min / 2 hours / half day)
- External dependency list (with replaceability assessment)
- Testing architecture analysis
- Deployment & ops description
- Known tech debt (extracted from TODO/FIXME)

## Quick Start

### 1) Clone

```bash
git clone https://github.com/gky051224/codebase-onboarding-skill.git
cd codebase-onboarding-skill
chmod +x install.sh
```

### 2) Install

**Recommended: auto-detect**

```bash
./install.sh
```

**Explicit platform**

| Scenario | Run from | Command | Installed at |
|----------|----------|---------|--------------|
| Claude Code | skill repo root | `./install.sh --platform claude-code` | `~/.claude/skills/codebase-onboarding-skill/` |
| Cursor (all projects) | skill repo root | `./install.sh --platform cursor` | `~/.cursor/rules/codebase-onboarding-skill/` |
| Cursor (single project) | target project root | `/path/to/install.sh --platform cursor --project` | `project/.cursor/rules/codebase-onboarding-skill/` |
| VS Code + Copilot | target project root | `/path/to/install.sh --platform copilot --project` | `project/.github/skills/codebase-onboarding-skill/` |

More options:

```bash
./install.sh --help
```

Supported platforms: `claude-code`, `copilot`, `cursor`, `windsurf`, `cline`, `codex`, `gemini`, `kiro`, `trae`, `goose`, `opencode`, `roo-code`, `antigravity`, `universal`

### 3) Verify

- Check that `SKILL.md` exists in the install directory
- Open a project and type `/codebase-onboarding-skill`

### 4) Trigger

In the target project's workspace:

```text
/codebase-onboarding-skill
```

With optional context:

```text
/codebase-onboarding-skill project background: e-commerce platform, 8-person team, rapid iteration
/codebase-onboarding-skill focus: backend
/codebase-onboarding-skill exclude: vendor, node_modules, dist
```

## Auto-Detection

The skill detects tech stack from:

| File | Extracted Info |
|------|----------------|
| `package.json` | Project name, dependencies, scripts |
| `pom.xml` / `build.gradle` | Java project info |
| `Cargo.toml` | Rust project info |
| `go.mod` | Go module info |
| `pyproject.toml` / `requirements.txt` | Python project info |
| `docker-compose.yml` | Service orchestration |
| `.env.example` | Environment variable template |
| `Makefile` | Common commands |
| `.github/workflows/` | CI/CD pipeline |

## Relationship with interview-analyzer-skill

[interview-analyzer-skill](https://github.com/Jaxon1216/interview-analyzer-skill) is a sister project:

| | codebase-onboarding-skill | interview-analyzer-skill |
|---|---|---|
| **Scenario** | New hire onboarding | Interview preparation |
| **Output** | Onboarding guide + architecture diagram | Study guide + STAR interview answers |
| **Trigger** | `/codebase-onboarding-skill` | `/interview-analyzer-skill` |
| **Best used** | First: understand the project | Then: prepare for interviews |

Install both for the complete workflow: understand your project, then ace the interview.

## Upgrading

Installed directories are copies — they don't auto-update.

```bash
cd codebase-onboarding-skill
git pull
./install.sh --platform <your-platform> [--project]
```

## FAQ

### Will scanning be slow?

No. The skill only reads key files (config, entry points, routes, models, test samples), not every line of code. Medium projects (<1000 files) typically finish in under a minute.

### How accurate are the generated docs?

The skill generates based on actual code content — all file paths are real. However, AI may have bias in design intent inference. Sections marked "推测" (inferred) need human verification.

### Which languages/frameworks are supported?

Optimized for:

- **Frontend**: React, Vue, Next.js, Nuxt, Svelte
- **Backend**: Express, Fastify, NestJS, Spring Boot, Django, FastAPI, Gin
- **Languages**: TypeScript, JavaScript, Python, Java, Go, Rust

### Which doc should I read first?

Start with `快速上手` (get it running, understand structure), then `架构详解` (deep dive into design).

## Contributing

Issues, PRs, and discussions welcome!

1. Fork this repo
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Commit: `git commit -m 'Add amazing feature'`
4. Push: `git push origin feature/amazing-feature`
5. Open a Pull Request

## License

This project is licensed under the **MIT License**. See **[LICENSE](LICENSE)** for details.

When using or redistributing: **please retain** copyright and license notices. For **commercial / derivative works**, please **attribute the source** (e.g., link to this repo).
