<!-- AI Context Standard v0.10.3 - Adopted: 2026-12-30 -->
# AI Assistant Initialization Guide — poisson-study

> **On every session start**: Read [`PROJECT_STATUS.md`](../PROJECT_STATUS.md) for this repo's state. The workspace's current task is in `poisson-log-analyzer/WORKSPACE_STATUS.md`.

## Repository Context

Educational scripts that explain Poisson's law. In `web-security-workspace` it is background material for the log analyzer. See [POISSON_ANIMATIONS_README.md](../POISSON_ANIMATIONS_README.md).

- `poisson_basics_animation.py` — Binomial → Poisson limit, spatial and temporal examples
- `poisson_law_animation.py` — compound Poisson process in chromatography (Pasti et al. 2005)
- `poisson_visualizations.ipynb` — displays the images the two scripts generate
- `panel2_phone_calls_explanation.md`, `SESSION_2024-12-12_poisson_animations.md` — notes

## Working Conventions

- Needs `numpy`, `scipy`, `matplotlib` and Pillow. Run the scripts from the repo root before opening the notebook.
- Generated `*.png`, `*.gif` and `*.pdf` files are git-ignored.
- The repo is public: do not add copies of copyrighted papers or real log data.
- Standard: https://github.com/freesemt/ai-context-standard
