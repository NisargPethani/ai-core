# ai-core

Shared brain for all AI assets — agents, skills, and rules.

Instead of copying the same files into every project, you define them once here and each project pulls only what it needs via symlinks.

**ai-core is the brain. `assets.json` is the shopping list. `installer/setup.py` does the shopping.**

---

## The idea

Three layers of AI context per project:

| Layer | What it is | Where it lives |
|---|---|---|
| `CLAUDE.md` | Project-specific context — stack, conventions, goals | Each project root |
| `.claude/` symlinks | Only the shared assets this project needs | Each project's `.claude/` |
| `ai-core` | Everything reusable — single source of truth | Here |

Update an asset in `ai-core` once. Every project that links it gets the update.

---

## Structure

```
ai-core/
├── .claude/
│   ├── agents/<name>/AGENT.md     — isolated specialist agents
│   ├── skills/<name>/SKILL.md     — named workflows Claude can execute
│   └── rules/<name>.md            — persistent instructions, optionally path-scoped
└── installer/
    └── setup.py                   — symlink installer
```

---

## Wiring up a new project

**1. Create `.claude/assets.json` in the project**

List the assets you want from `ai-core`:

```json
{
  "agents": [
    "researcher"
  ],
  "skills": [
    "debug",
    "write-tests"
  ],
  "rules": [
    "api-standards"
  ]
}
```

**2. Run `setup.py`**

```bash
python /path/to/ai-core/installer/setup.py /path/to/my-project
```

Symlinks are created under `.claude/` matching the same paths as in `ai-core/.claude/`. Re-running updates existing symlinks safely.

**3. Write a `CLAUDE.md` at the project root**

Project-specific context only — stack, conventions, what Claude should know about this codebase. The shared assets handle the rest.

---

## Result

```
my-project/
├── CLAUDE.md                              ← project context
└── .claude/
    ├── assets.json                        ← shopping list (only unique file per project)
    ├── agents/
    │   └── researcher/
    │       └── AGENT.md                  → ai-core/.claude/agents/researcher/AGENT.md
    ├── skills/
    │   ├── debug/
    │   │   └── SKILL.md                  → ai-core/.claude/skills/debug/SKILL.md
    │   └── write-tests/
    │       └── SKILL.md                  → ai-core/.claude/skills/write-tests/SKILL.md
    └── rules/
        └── api-standards.md              → ai-core/.claude/rules/api-standards.md
```

**ai-core is the brain. `assets.json` is the shopping list. `installer/setup.py` does the shopping.**

---

## Branch conventions

**Assets** — `<action>/<asset-type>/<name>`

| Action | When to use | Example |
|---|---|---|
| new | Adding a new asset | `new/skill/write-tests` |
| update | Modifying an existing asset | `update/agent/researcher` |
| fix | Bug fix on an asset | `fix/skill/debug` |
| delete | Removing an asset | `delete/command/review` |

Asset types: `agent`, `skill`, `rule`

**Infra** — `<type>/<name>`

| Prefix | When to use | Example |
|---|---|---|
| `setup/` | Repo structure, `setup.py`, `assets.json` format | `setup/assets-format` |
| `docs/` | README or documentation | `docs/usage` |

---

## Commit conventions

`<action>: <what changed>`

| Action | When to use | Example |
|---|---|---|
| new | Adding a new asset | `new: add researcher agent` |
| update | Modifying an existing asset | `update: improve write-tests skill` |
| fix | Bug fix | `fix: correct symlink overwrite in setup.py` |
| delete | Removing an asset | `delete: remove review command` |
| setup | Repo structure, `setup.py`, `assets.json` format | `setup: restructure assets.json format` |
| docs | README or documentation | `docs: update branch conventions` |
