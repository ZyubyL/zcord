# Contributing to Zcord

First of all, thank you for your interest in contributing!

## AI usage policy

AI is used to spot human errors, review code, and flag security problems.
**All code SHOULD be reviewed and implemented by a human**.
Consider following the same policy in your contributions.

How much AI is ok depends on how AI-driven the change is:

- **Fully AI-driven** - not too fond of it. But the change should be reasonably small and the author can explain it
- **Mostly AI-driven** - small refactors or bug fixes
- **Human written with AI assistance** - this is the AI policy of this project - is accepted for feature contribution

AI assistance must be disclosed in the pull request.

The agents must follow `AGENTS.md` and this `CONTRIBUTING.md` guidance.

The skill [`ponytail`](https://raw.githubusercontent.com/DietrichGebert/ponytail/refs/heads/main/.openclaw/skills/ponytail/SKILL.md) can be helpful for making minimal changes.

## Getting started

### Prerequisites

- Python 3.14+
- [`uv`](https://docs.astral.sh/uv) for tooling

### Clone the repository

```sh
git clone https://github.com/zyubyl/zcord.git
cd zcord
```

### Install development dependencies

```sh
uv sync --dev
```

> [!NOTE]
> If you are not on Windows, you can add the optional `[speed]` extra.
>
> ```sh
> uv sync --dev --extra speed
> ```

## Checks

Run these checks before opening a PR to speed up CI checks:

```sh
uv run ruff check src/zcord
uv run ty check src/zcord
uv run pytest
```

Docs preview:

```sh
uv run mkdocs serve
```

## Coding conventions

- Python 3.14+ idioms (PEP 649)
- Use `MISSING` for "not provided" arguments
- Write minimal, reproducible, testable functions, even when they are only called once
- `ruff` enforces 80 line length and double quotes

## Tests

Tests live in `tests/` and run with `uv run pytest`.
Add tests for behavior that is non-obvious or user-visible. Don't add tests just to inflate the numbers.

## Versioning and changelog

1. Don't bump any version numbers. This includes:
    - The library itself (bumped in the version bump PR)
    - Dependencies in `pyproject.toml` (bumped by the `renovate` bot)
1. Don't edit `docs/CHANGELOG.md` (edited in the version bump PR)
1. Don't edit `AGENTS.md` (unless the PR is all about updating `AGENTS.md`)

## Pull requests

- Target `master` branch
- Keep the PR small and focused on one change
- State what changed and why
- Link any related issues

## AI code review

This project uses CodeRabbit and Sourcery to assist with PR review.
Automated review are disabled. PR authors can manually trigger an AI review by commenting

```
@coderabbitai review
```

or with Sourcery,

```
@sourcery-ai review
```

AI-generated review are advisory and should be reviewed by PR author before making changes.
