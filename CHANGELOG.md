# Changelog

## v0.1.0 (2026-12-29)

### Added
- **Four standing role prompts (Chinese & English)**: Coordinator, Hypothesis Builder, Challenger, and isolated Tutor in `roles/` and `roles/en/`.
- **Eight bilingual workflow templates (`templates/`)**: canonical `STATE.md`, handoff card, same-version receipt, hypothesis proposal, decision record, experiment plan & authorization request, result report, and acceptance checklist.
- **Bilingual guides & walkthroughs (`docs/`)**: first-session setup (`ORCA.md` / `ORCA.en.md`), copy-ready bilingual handoff card (`FIRST_HANDOFF.md`), end-to-end illustrative walkthrough (`WALKTHROUGH.md` / `WALKTHROUGH.en.md`), rule check (`RULE_CHECK.md` / `RULE_CHECK.en.md`), and synthetic case documentation (`EXAMPLE_RESULTS.md` / `EXAMPLE_RESULTS.en.md`).
- **Offline synthetic example (`examples/moving_average.py`)**: zero-dependency Python 3.9+ stdlib script comparing trailing 7-point moving average against naive last-value baseline across two noise regimes (`seed=20261229`).
- **Eight bilingual SVG illustrations (`assets/`)**: Hero banners, system architecture diagrams, five-step workflow storyboards, and measured synthetic result charts.
- **Open-source metadata**: MIT `LICENSE`, `.gitignore`, `CITATION.cff`, `CONTRIBUTING.md`, and `CHANGELOG.md`.

### Unverified Scope (Honest Disclosure)
- Specific Orca GUI menus, automatic message routing, and live end-to-end multi-session human runs have not been verified in v0.1.0; this release is a manual, platform-agnostic research workflow.
- The bundled `examples/moving_average.py` output is a single fixed-seed synthetic demonstration and does not support general empirical inference.
