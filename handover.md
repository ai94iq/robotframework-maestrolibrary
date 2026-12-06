# Handover

## State (2026-12-06)

- `main` is at `cd8c185` (one unreleased fix after tag `v1.0.2`, 2026-11-05); 0.6.0 brought Studio and its desktop bundles on the GitHub release. Python floor 3.12.
- Run: `python -m MaestroLibrary.studio [--device ID] [--app APP_ID] [--max-size PX] [--video-encoder NAME]`; `pip install -e ".[studio]"` installs PySide6 6.12.1, av 19.0.2 and grpcio 1.86.0. `--self-check [FILE]` checks a build without a device.
- Code: `locators.py` (hit testing, locator choice), `studio.py` (`Session`, `main`, `self_check`), `stream.py` (`ScrcpyStream`), `driver.py` (`DriverReader`), `studio_qt.py` (window and workers), `studio_icons.py` (Lucide 1.55.0); `packaging/` builds the desktop bundles.
- Threads: the UI; `ActionWorker` runs Maestro steps and screen reads in order (at most one read queued); a second `ActionWorker` sends Android touch steps (tap, long press, swipe, Back) and plain typing with adb (a failed adb call records nothing) and does line edits; steps change worker only when the other is idle; `StreamReader` decodes the scrcpy stream, keeping the newest frame. The MCP client takes one call at a time.
- Android tree reads go to Maestro's driver over gRPC (`DriverReader`, an adb forward to device port 7001) and fall back to MCP `inspect_screen`.
- One `maestro mcp` process serves every device: a device switch points the library at the new device and restarts only the live view.
- Tools are found on PATH, then in the installers' folders (`~/.maestro/bin`, Android SDK `platform-tools`, Homebrew); never the working directory.
- Desktop bundles: CI's `bundles` job builds and self-checks Windows `.exe`, Linux `.tar.gz` and macOS `.dmg` (arm64, Intel) on every run; `release-bundles` attaches them with `SHA256SUMS` on a `vX.Y.Z` tag. Unsigned.

## Run

```
python -m pytest -q utest                                        # no device needed
python -m robot --dryrun --pythonpath src --output NONE --report NONE --log NONE atest
python -m bandit -q -c pyproject.toml -r src
```

## Verified

- Unit tests (188), coverage gate (85%; 91% now), bandit and the atest dry run pass at each commit; pip-audit clean; dependencies re-checked 2026-12-06 (PyPI lists no vulnerabilities for av 19.0.2 and pillow 13.0.0); the bundle pins moved to them; the Linux bundle built and self-checked in WSL on 2026-12-06 (LGPL, 5 frames decoded); Windows and macOS are untested until the release CI.
- On the phone (Samsung A70, Android 15) and a Pixel 9 emulator, 2026-10-10, in the real window:
  - End to end 18 of 18: tap, type, Back, Launch, right-click assert, swipe, Inspect, inspector Tap, element list, element boxes, Undo, Pause, Save. The saved test replays with robot (PASS).
  - Screenshot fallback without scrcpy: the state reads screenshots, the view refreshes after each step, steps still record.
  - Touch line confirmed 0.13 to 0.17 s after a click; device switch back to live in 0.7 s (emulator) and 2.2 s (phone); Elements show a new screen 0.17 to 1.60 s after a tap.
- Linux bundle in WSL against the phone over adb Wi-Fi (details in `plan.md`, Measured); Linux and macOS arm64 bundles built and self-checked in CI.
- impeccable detect on an HTML copy of the window, light and dark: no findings.

## Not verified yet

- Studio on a real macOS desktop (no Mac here); the iOS simulator run of 2026-10-11 covers the library, not the Studio window.
- The tree-read speed-ups were measured before the review fixes in `dde9ed4`; the end-to-end run after them passed 18 of 18 on 2026-10-11 (plan.md), but the speed-ups were not re-timed.
- Bundles are unsigned; Gatekeeper and SmartScreen behavior, LGPL relinking for the onefile exe, and the CI Python matrix are not researched.

## Next

- Local Windows bundle build: `build.cmd` in the session scratchpad (MSYS2 in C:\msys64, VS Build Tools 2022).
- fms-flutter-automation: iOS hold lifted (owner, 2026-12-06); image change python:3.14-alpine still to do.
- Release the unreleased fix only when the owner says so, then raise the skill floors.
- Assertions and Launch still run through Maestro (5 to 14 s).
