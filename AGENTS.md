# AGENTS.md

## What this is

MaestroLibrary (`robotframework-maestrolibrary` on PyPI) is a Robot Framework library that drives Android and iOS
apps through Maestro. It talks to `maestro mcp` over stdio (`mcp.py`), reads the screen tree from Maestro's driver
over gRPC (`driver.py`), and turns flows into Robot tests (`flow2robot.py`). Studio is a PySide6 and PyAV desktop
app on top of it (`studio.py`, `studio_qt.py`, `stream.py`). Python 3.12 or newer.

## Layout

- `src/MaestroLibrary/__init__.py`: the library class, `__version__`, keyword registration.
- `src/MaestroLibrary/keywords/`: one `*Keywords` class per file, `@keyword` methods that call `self.lib.run_commands(...)`.
- `src/MaestroLibrary/locators.py`: locator strings to Maestro selectors, hit testing.
- `utest/`: unit tests, no device needed (`fake_mcp.py` stands in for Maestro).
- `atest/`: Robot suites that need a device or emulator.
- `docs/`: site (`index.html`), `maestro-cli.md`, `distribution.md`, `studio.md`.
- `packaging/`: Studio desktop bundles. `.github/workflows/ci.yml`: CI.
- `plan.md`, `handover.md`, `CHANGELOG.md`: project state.

## Build, test, lint

Run from the repo root.

```
python -m pip install -e ".[convert,studio]" pytest coverage bandit pyright "build>=1.6.1" "twine>=7.0.0"
python -m pytest -q utest
python -m coverage run --branch --source=src/MaestroLibrary -m pytest -q utest
python -m coverage report --fail-under=85
python -m robot --dryrun --pythonpath src --output NONE --report NONE --log NONE atest
python -m bandit -q -c pyproject.toml -r src
python -m pyright src
python -m build
python -m twine check --strict dist/*
```

Device suites: `python -m robot --pythonpath src atest/<file>.robot` with an emulator or phone attached and Maestro
and adb on PATH.

## Release

1. Bump `__version__` in `src/MaestroLibrary/__init__.py`; move CHANGELOG's Unreleased entries under the new version.
2. Run the checks above locally. CI runs only when a GitHub release is published.
3. Push `main`, then create the release `vX.Y.Z`. The tag must equal `__version__`. CI builds the four Studio
   bundles and publishes to PyPI by trusted publishing.

## Hard rules

- Never push, tag or release without the owner's yes; show `git log origin/main..HEAD` first.
- No comments in code unless a license header, tool directive or docstring. No dates, names or history in them.
- Plain ASCII in Markdown and commit messages.
- Follow the clean-code rules; pyright and bandit stay clean on changed files; every behavior change has a unit test.
- Commits are `type: title`, 50 characters or fewer (`feat`, `fix`, `docs`, `chore`, `refactor`, `test`).
  No AI, assistant or co-author lines.
- Files use CRLF; keep each file's line endings when editing.
- Docs and counts in `docs/index.html` follow the keyword list: update them when keywords change.
- Check behavior with a live run before documenting it.
