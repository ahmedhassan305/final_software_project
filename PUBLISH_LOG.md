# Publish Log

## 2026-05-03

- Started preparing `final_software_project` for publication to GitHub.
- Confirmed the folder was not already a Git repository.
- Confirmed Git is installed and GitHub CLI (`gh`) is not installed.
- Reviewed project files and identified generated files that should not be pushed: `__pycache__/`, `.pytest_cache/`, and runtime SQLite database files.
- Confirmed `app.py` creates and seeds the SQLite database automatically, so teammates can run the project after installing dependencies.
- Added `.gitignore` for Python caches, pytest cache, virtual environments, local environment files, and runtime database files.
- Updated `README.md` to clarify that `database.db` is created locally and is not committed.
- Ran `pytest`; all 6 tests passed.
- Installed GitHub CLI with `winget`, but the current shell did not pick up `gh` on PATH yet.
- Added `.gitattributes` so PDFs and PNGs are committed as binary files.
- Regenerated `docs/REPORT.pdf` using `docs/generate_report_pdf.py`.
- Removed the extra generated `docs/REPORT_polished.pdf` from the committed project scope because the README references `docs/REPORT.pdf` as the deliverable PDF.
- Amended the initial commit after normalizing binary file handling.
- Confirmed the working tree is clean except ignored local files: `.pytest_cache/`, `__pycache__/`, `tests/__pycache__/`, and `database.db`.
- Confirmed GitHub CLI version 2.92.0 is installed at `C:\Program Files\GitHub CLI\gh.exe`.
- Publishing is blocked until GitHub CLI authentication is completed with `gh auth login`.
