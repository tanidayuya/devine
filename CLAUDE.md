# CLAUDE.md

Guidance for Claude Code (and other AI assistants) when working in this repository.

## Repository status

This repository (`tanidayuya/devine`) is currently a **blank slate**. As of this writing it contains only:

- `README.md` — a single-line title (`# devine`)
- `CLAUDE.md` — this file

There is no source code, no build system, no tests, no dependencies, and no CI configuration yet. The project name and purpose have not been defined in-repo.

Because of this, most conventions below are **provisional**. Update this file as soon as real structure (language, framework, tooling) is introduced.

## Working in this repo

### Before assuming anything

- Do **not** invent a tech stack, directory layout, or framework. If the user asks for a feature, first ask what language/stack they want — unless they have already specified one.
- Re-check the actual file tree (`ls`, `Glob`) before acting; this file may lag behind reality.
- Keep changes minimal and focused on what was requested. Avoid scaffolding speculative directories or tooling "just in case".

### When adding the first real code

When the project gains actual structure, update this file to document:

1. **Language & runtime** (e.g. Python 3.12, Node 20, Go 1.22)
2. **Package manager / build tool** (e.g. `uv`, `pnpm`, `cargo`, `make`)
3. **Directory layout** — where source, tests, and configuration live
4. **Common commands**:
   - Install dependencies
   - Run the app / main entry point
   - Run tests
   - Lint / format / typecheck
5. **Testing conventions** — framework, where tests live, how to run a single test
6. **Coding conventions** — style guide, naming, any non-obvious patterns
7. **Architecture notes** — key modules and how they fit together (once non-trivial)

## Git workflow

- Default branch: `main`
- Feature work happens on branches. For Claude Code sessions, use the branch name provided in the session instructions (e.g. `claude/<topic>-<suffix>`). Do **not** push directly to `main`.
- Commit messages: short imperative subject line; add a body when the "why" isn't obvious from the diff.
- Do **not** open pull requests unless the user explicitly asks for one.
- Prefer new commits over `--amend` or history-rewriting operations on pushed branches.

## GitHub

- This repo is accessed via the GitHub MCP server tools (`mcp__github__*`). The `gh` CLI is not available.
- MCP access is scoped to `tanidayuya/devine` only.
- Be frugal with PR/issue comments — only reply when genuinely necessary.

## Tool usage reminders

- Use dedicated tools (`Read`, `Edit`, `Write`, `Glob`, `Grep`) instead of shelling out to `cat`, `sed`, `find`, `grep`.
- Run independent tool calls in parallel where possible.
- Don't create files (especially docs like `README.md`) unless they're actually needed for the task.

## Maintenance

Whenever the repository's structure, stack, or workflow changes meaningfully, update this file in the same commit so future sessions start from accurate context.
