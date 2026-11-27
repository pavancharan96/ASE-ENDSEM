# Python CI Demo

A small Python calculator project with unit tests and GitHub Actions CI.

## Run locally

```bash
python -m venv .venv
```

Activate the environment:

- Windows PowerShell: `.venv\\Scripts\\Activate.ps1`
- macOS/Linux: `source .venv/bin/activate`

Install tools and run checks:

```bash
pip install -r requirements-dev.txt
ruff check .
pytest -v
```

## GitHub Actions

The workflow at `.github/workflows/python-ci.yml` runs on every push and pull
request. It checks out the code, installs Python dependencies, runs Ruff linting,
and executes the pytest unit tests.

## Push to GitHub

Create an empty repository on GitHub, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Add Python project with tests and GitHub Actions CI"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own GitHub repository URL. After pushing, open
the repository's **Actions** tab to see the workflow run.
