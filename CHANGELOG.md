# Changelog

All notable changes to Creature Forge are recorded here.
The format follows Keep a Changelog, and versions follow Semantic Versioning.

## [Unreleased]

### Added
- intent.md and plan.md describing what we are building and in what order (MY-90)
- Project skeleton with uv, pyproject.toml and uv.lock (MY-91)
- CI on GitHub Actions: Ruff lint and format, mypy, pytest with an 80 percent coverage floor, and pip-audit (MY-91)
- Pre-commit hook running Ruff and mypy before each commit (MY-91)
- Dependabot weekly updates for Python packages and GitHub Actions (MY-91)
- Decision note 0002 for the shared LLMProvider package (MY-92)

### Changed
- intent.md, plan.md and README.md aligned with updated project standards: shared provider package, evals on real output outside CI, prompt files, run id logging, run metrics and named design patterns (MY-92)
- Repository made public so the required CI check is enforced on main (MY-92)
