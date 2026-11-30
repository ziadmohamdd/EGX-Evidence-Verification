# CI/CD pipeline: simple partner guide

*Converted on 30 November 2026 from Ahmed's `docs/ci-cd.pdf` (added in commit 372a7c9), which this file replaces because the repository keeps no PDFs. The text below is the guide as written.*

> **Status (added at conversion):** only the test part of this guide is set up, as `.github/workflows/tests.yml` (commit dd114b8). It installs the package with `.[dev,stats]` and runs `python -m pytest -q -p no:cacheprovider` on `windows-latest` for pushes to `main`, pull requests and manual runs. The build and artifact job (step 6) was left out because the paper does not need a package. As of 30 November 2026 GitHub reports "Actions has been disabled for this user", so the workflow does not run until Actions is enabled on the account.

## What it is

A Windows-only GitHub Actions pipeline for unit tests + regression tests. It is not production deployment, not brokerage, and not a frozen paper run.

## What it will do on windows-latest

1. Check out the repo and `vendor\TradingAgents` submodule.
2. Set up Python 3.12 and cache pip.
3. Install `vendor\TradingAgents` + `egx-guide` + `.[dev]` + `.[stats]`.
4. Run offline: `python -m pytest -q -p no:cacheprovider`.
5. Smoke-import `egx_guide`, `pipeline.build_graph`, `score.load_references`.
6. CD artifact: after tests pass, `python -m build`; upload `dist\*` as `egx-guide-dist`.
7. Stop. No deploy. No paper run. No data changes.

## What it provides

Automatic green/red check on PRs and main. Regression protection for numbers, models, cases, PDF/scan reading, OCR, LLM, pipeline, verifier, portfolio checks, scoring, reference sheet, sheetcheck, rating, stats. `test_stats` runs because `.[stats]` is installed. Windows synthetic PDFs use `C:\Windows\Fonts\arial.ttf`. Package build + artifact. No secrets or generated caches uploaded.

## What it does NOT change / affect our flow

Only adds `.github\workflows\ci-cd.yml`. It does not change src code, prompts, evidence-verifier rules, mandatory portfolio checks, models, pipeline, tests, evaluation plan, methods draft, `GLOSSARY.md`, cases, reference sheet, `figures.json`, data, runs, reports, or README. It does not change Recommended Plan, User-Directed Simulation, Current Portfolio, Proposed Portfolio, Information Cutoff, Source Value, Verified Financial Figure, Ambiguous Financial Figure, or conditions A/B/C/D.

CI adds a check before merge; red tests must be fixed. CD is not production deploy. No external model calls in CI. No `GOOGLE_API_KEY`, `OPENROUTER_API_KEY`, `SOVEREIGNEG_API_KEY`, no paid API, no fallback model. Frozen paper workflow remains separate.

`freeze-v1` is not created by this pipeline. Frozen paper runs are not part of ordinary CI. After `freeze-v1`, any code/prompt/verifier/case/reference change requires redoing runs and logging deviation; CI does not hide that.

## How to implement correctly on Windows

Create `.github\workflows\ci-cd.yml`. Use `on:` push main + tags `freeze-*`, `pull_request`, `workflow_dispatch`. `permissions: contents: read`. `concurrency`. `runs-on: windows-latest`. `shell: pwsh`. `actions/checkout@v4` with `submodules: recursive`. `actions/setup-python@v5` python 3.12 cache pip.

**test job:** `python -m pip install --upgrade pip`; `python -m pip install -e vendor\TradingAgents -e ".[dev]" -e ".[stats]"`; `python -m pytest -q -p no:cacheprovider`; smoke-import.

**build job:** needs test; same triggers for main/`freeze-*` + `workflow_dispatch`, not PR; `python -m pip install build`; `python -m build`; `actions/upload-artifact@v4` name `egx-guide-dist` path `dist\`.

Commit: `git add .github\workflows\ci-cd.yml`; `git commit -m "Add Windows CI/CD pipeline"`; `git push`. Read GitHub Checks. Green test = passed. Download artifact `egx-guide-dist`. No production deploy.

## Local Windows equivalent

```powershell
git submodule update --init --recursive
python -m venv .venv
.venv\Scripts\python -m pip install -e vendor\TradingAgents -e ".[dev]" -e ".[stats]"
.venv\Scripts\python -m pytest -q -p no:cacheprovider
.venv\Scripts\python -m pip install build
.venv\Scripts\python -m build
```

## Correctness checklist

No API keys in repo; no `.env`; no paid model calls in CI; no external model runs in test; don't lower tests; don't skip `test_stats` if `.[stats]`; `windows-latest` + `pwsh`; backslash paths; submodules recursive; contents read; no cache; no data mutation; no artifact upload of secrets/PDFs/`.venv`/`.DS_Store`; CD after test; frozen paper separate.

**Scoring note:** use `--references data\references\cases`, not `data\references`, for `egx_guide.score` and `egx_guide.stats`, because `load_references` would read `figures.json`.

## One sentence

Add Windows GitHub Actions: install package + `.[dev]` + `.[stats]`, run offline pytest, smoke-import, then `python -m build` and upload `dist\*`; improves unit/regression reliability without changing research code, data, reference answers, `freeze-v1`, frozen runs, or production deployment.

## Glossary

Use `GLOSSARY.md`. No `GLOSSARY-MAP.md`. Terms: Investor Profile; Current Portfolio; Proposed Portfolio; Recommended Plan; User-Directed Simulation; Source Value; Verified Financial Figure; Ambiguous Financial Figure; Information Cutoff; Evidence Item; FigureClaim; Evidence Verifier; Mandatory Portfolio Checks; A/B/C/D.
