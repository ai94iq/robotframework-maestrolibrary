# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions: [SemVer](https://semver.org/).

## Contents

- [Unreleased](#unreleased)
- [1.2.0](#120---2026-12-06)
- [1.1.0](#110---2026-12-06)
- [1.0.2](#102---2026-11-05)
- [1.0.1](#101---2026-11-03)
- [1.0.0](#100---2026-11-03)
- [0.7.0](#070---2026-10-14)
- [0.6.3](#063---2026-10-11) to [0.6.0](#060---2026-10-11)
- [0.5.0](#050---2026-10-10)
- [0.4.2](#042---2026-10-09) to [0.3.0](#030---2026-10-09)
- [0.2.0](#020---2026-10-08)
- [0.1.2](#012---2026-10-07) to [0.1.0](#010---2026-10-07)

## [Unreleased]

## [1.2.0] - 2026-12-06
### Added
- `Swipe From Element` swipes up, down, left or right from an element, or from a `point` inside it (Maestro 2.8.0 syntax).
- `Tap Element At` taps a point inside an element, in percent of the element.
- `Input Random` types random Text, Number, Email, PersonName, CityName, CountryName or ColorName into the focused field; `length` sets the size of Text and Number.
- `Paste Text` sets the clipboard and pastes in one Maestro call.
- `flow2robot` converts the matching flow commands: `swipe` from an element, `tapOn` with a `point`, `inputRandom*` and `setClipboard` followed by `pasteText`.

### Documentation
- `docs/maestro-cli.md` lists which flow commands have a keyword and which stay with `Run Flow`, and records that Maestro 2.13.0 rejects `relativePoint` and keeps `retryTapIfNoChange` working.

## [1.1.0] - 2026-12-06
### Added
- `Save Source` writes the view hierarchy to a file; `Source Should Match Baseline` compares the
  screen with a saved hierarchy (ids, texts, classes; bounds ignored) and lists what was added,
  removed or renamed. It writes the baseline when none exists or `update=True`. It reads
  `Get Source` and `maestro hierarchy` JSON.
### Fixed
- `Page Should Contain Element`, `Page Should Not Contain Element` and the other screen
  snapshot checks match `id=` and `id_regex=` against the whole resource id or the part after
  its last `/`, as Maestro does, so `id=fragment_fab` finds `org.app:id/fragment_fab`.
### Changed
- Studio desktop bundles build on newer pins: FFmpeg 9.0.3 (its fixes cover swscale writes past
  the width and a 64-bit size in the H.264 parser, both in what the bundle builds), PyAV 19.0.2,
  Pillow 13.0.0, PyInstaller 6.22.3, delvewheel 1.13.2 and delocate 0.13.0. The Linux bundle was
  built and self-checked with them (LGPL FFmpeg, no GPL or nonfree parts, 5 frames decoded);
  Windows and macOS are first built by this release's CI.
- Checked against Maestro 2.13.0 (the library's floor stays 2.11.0): the driver proto and its
  port 7001 are unchanged from 2.11.0, a pixel mismatch still writes `<reference>_diff.png`
  beside the reference, a `runFlow` to a missing file fails the run, and `toggleDarkMode`,
  `assertDarkMode` and `assertLightMode` run through `Run Flow`.
- `maestro mcp` starts with `MAESTRO_DISABLE_UPDATE_CHECK=true`, so no update notice reaches it.
- Dependency floors: pyyaml 6.0.4 (`convert` extra), PySide6 6.12.1 (`studio` extra).
### Documentation
- `Capture Page Screenshot` says its image is downscaled to 2000 px on the longer side, so a
  screen reference made with it never matches `Screenshot Should Match`; `Screenshot Should Match`
  says the same.
- `docs/maestro-cli.md`: the `record` row names what the recording keywords use (adb
  `screenrecord`, `simctl recordVideo`), the `check-syntax` row says what a missing sub-flow does,
  and `toggleDarkMode` is listed as reachable through `Run Flow`.
- The README and the release notes say the macOS Studio window has not been run on a real Mac,
  that Studio has not been tried against an iOS simulator, and how to use your own FFmpeg or Qt.
- `docs/distribution.md` says CI runs when a release is published, not on every push; `docs/maestro-cli.md` lists the swipe-from-point, `relativePoint`, `retryTapIfNoChange` and `setClipboard` flow forms as reachable through `Run Flow`.
- The project site was redesigned.

## [1.0.2] - 2026-11-05
### Changed
- The PyPI Homepage link points to the new project site (GitHub Pages); the source link is now
  listed as Source.

## [1.0.1] - 2026-11-03
### Fixed
- `Screenshot Should Match` also shows a difference image on a file system that keeps
  modification times in 2 s steps (FAT, some network shares), where a fresh diff could read as
  older than the comparison and was skipped.
- The Studio bundle build retries the FFmpeg source download on network failures, a body cut off
  midway included, and stops at once on a local write error such as a full disk.

## [1.0.0] - 2026-11-03
### Added
- `Screenshot Should Match` shows the difference image Maestro writes (`<reference>_diff.png`)
  when the comparison fails on pixels; a size mismatch writes none, so nothing is shown.
- The acceptance suite takes the Settings search field and the label that opens it from
  `${SEARCH}` and `${SEARCH_ENTRY}` (defaults: the stock emulator's Google search package and
  "Search settings"), and `atest/keyevent.robot` uses the same variable instead of its own literal,
  so the suite also runs on a phone whose Settings differs from the emulator image.
### Changed
- Maestro 2.12.1 ran the acceptance suite: 50/50 on a Pixel 9 AVD with a window, 50/50 on a
  Samsung A70 (`SEARCH_APP=com.android.settings.intelligence`, `SEARCH=android:id/search_src_text`,
  `SEARCH_ENTRY=Search Settings`), and 47/50 on the same AVD headless, where the two failures were
  order-dependent and passed alone and in the windowed run, and the scrcpy test skipped without a
  display.

### Upgrade guide (from 0.7.0)

- Update the package: `pip install --upgrade robotframework-maestrolibrary` (1.0.0).
- Maestro CLI: 2.11.0 or newer; measured on 2.12.1. No keyword changes are needed for the
  upgrade itself.
- If you run the acceptance suite on a phone whose Settings differs from the stock emulator
  image, pass `SEARCH_APP`, `SEARCH` and `SEARCH_ENTRY`. Their defaults are unchanged, so the
  suite still runs as before on an emulator.
- `Screenshot Should Match`: nothing to change. A pixel mismatch now leaves
  `<reference>_diff.png` beside the reference and links it in the log; a size mismatch
  writes none.
- No breaking changes. `ROBOT_LIBRARY_VERSION` is `1.0.0`. `__version__` moved from `0.7.0`
  to `1.0.0`.

## [0.7.0] - 2026-10-14
### Added
- `Scroll Down` and `Scroll Up` take `x`: swipe along that column (percent of the width) instead
  of the middle, so a signature pad, map or canvas does not take the swipe as a drawing; the scroll
  also stops when the screen no longer changes.
### Changed
- `Get Text` on an element with no text of its own (a Flutter `Semantics(identifier:)` wrapper)
  returns the first text inside it instead of an empty string.
- A Maestro "Illegal character" failure says to restart the emulator.

## [0.6.3] - 2026-10-11
### Changed
- iOS support is no longer marked WIP: it ran on an iOS simulator (element keys and locators,
  typing, `Kill Application`, the simulator's log stream, screen recording, `Clear Keychain`,
  `Hide Keyboard` with `key_name`), so the one-time "iOS support is WIP and untested" warning is
  gone. Not tested on iOS yet: `Click Alert Button`, `Hide Keyboard` without `key_name`, and
  screen mirroring.

## [0.6.2] - 2026-10-11
### Fixed
- iOS `Stop Screen Recording`: when `xcrun simctl io recordVideo` exits without a video, the failure
  message now ends with what simctl printed (`simctl said: ...`) instead of only its exit code. Found on
  the first iOS simulator run, where the recorder exited with 16 and said nothing.

## [0.6.1] - 2026-10-11
### Fixed
- Studio's device switcher now lists devices connected while it is open (an emulator started or a phone
  plugged in later): each idle poll checks `adb devices` and reads Maestro's device list again only when it
  changes.
- Studio's device pill keeps the device name next to its status dot when the state changes from
  connecting to live.

## [0.6.0] - 2026-10-11
### Added
- Studio: `python -m MaestroLibrary.studio` (the `studio` extra: PySide6, PyAV) shows the device
  screen live (scrcpy's H.264 stream) and records a Robot test while you act on it: click, type,
  drag, right-click assertions, control-bar steps; Inspect mode shows suggested locators and
  attributes. On Android, touch steps go through adb and are recorded in about 0.15 s, plain
  typing goes through adb in about 0.3 s instead of 4 s (other text and secrets still go through
  Maestro), and the element tree is read from Maestro's on-device driver (0.45 s against 2.2 s;
  `grpcio` joins the `studio` extra). A device switcher for several connected devices, a theme
  button (System, Light, Dark; remembered) and keyboard shortcuts.
- Studio desktop bundles on each GitHub release: Windows `.exe`, Linux `.tar.gz`, macOS `.dmg` (arm64 and
  Intel), built with PyInstaller and an LGPL FFmpeg that only decodes H.264 (no GPL parts; the build checks it).
  Unsigned for now. `find_exe` also looks where the installers put maestro and adb, for apps opened from Finder.
### Fixed
- `Capture Page Screenshot` and the other screenshot keywords work outside a Robot run (plain Python,
  Studio): they save to the working directory instead of failing with `RobotNotRunningError`.
### Changed
- Python 3.12 or newer is required (3.10 reached end of life on 2026-10-01; 3.12 is supported until
  2028-10).

## [0.5.0] - 2026-10-10
### Added
- `python -m MaestroLibrary.flow2robot flow.yaml` converts a Maestro flow, such as one recorded in
  Maestro Studio, to a Robot test; commands without a keyword become an inline `Run Flow`. Needs
  the `convert` extra (PyYAML).
- `record_flows=True` import argument: each test's Maestro commands are written to
  `flows/<n>-<test>.yaml`, a flow `maestro test` replays; `Input Password` is recorded as
  `${PASSWORD}`.

## [0.4.2] - 2026-10-09
### Changed
- The source is public on GitHub (https://github.com/ai94iq/robotframework-maestrolibrary); the PyPI page links to it, its issues and this
  changelog. CI and PyPI publishing run on GitHub Actions.

## [0.4.0] - 2026-10-09
### Added (iOS: WIP, untested; no Mac was available)
- iOS simulator log per test (`xcrun simctl spawn ... log stream`) in the same `logcat/` files.
- iOS simulator screen recording (`xcrun simctl io ... recordVideo`); Start Screen Mirroring is a
  no-op on iOS.
- `Clear Keychain` (iOS), `Click Alert Button`, `Hide Keyboard    key_name` on iOS.
- One warning when an iOS device is used, saying iOS support is WIP.
### Changed
- Go Back, Press Key Back/Power/Tab (and Press Keycode 4), Set Airplane Mode and Execute Adb Shell
  fail at once on iOS instead of reaching adb or passing without effect.

## [0.3.0] - 2026-10-09
### Added
- Logcat: every test's `adb logcat` is streamed to `logcat/<n>-<test>.txt` in the output
  directory and linked in the log (import argument `logcat`, on by default).
- `Start Screen Mirroring` / `Stop Screen Mirroring` and the `mirror` import argument: the
  Android screen in a scrcpy window.
### Changed
- adb is found by running `adb version`.
### Security
- `maestro`, `adb`, `scrcpy` and `taskkill` are looked up only in PATH's absolute directories.
  Windows (and `shutil.which` there) otherwise runs an exe from the working directory first, so
  an `adb.exe` in a checked-out test repository ran instead of the real one.
- A program found under the name `adb` or `scrcpy` is used only if its version output reads like
  the real tool (`adb version`, `scrcpy --version`), and `maestro` only if its MCP server names
  itself `maestro`; otherwise it is stopped and refused. This catches a wrong or impersonating
  binary, though a deliberate fake has already run once when it is checked.

## [0.2.0] - 2026-10-08
### Added
- App state: `Clear Application State`, `Kill Application`, `Set Application Permissions`, and
  `Open Application    permissions=...`.
- `Run Flow` on a directory of flows, with `include_tags` / `exclude_tags` (a list or one tag).
- Device: `Set Location`, `Travel`, `Landscape`, `Portrait`, `Set Orientation`,
  `Set Airplane Mode`, `Set Dark Mode`, `Add Media`.
- Visual: `Capture Element Screenshot` (PNG) and `Screenshot Should Match` (Maestro's
  assertScreenshot, whole screen or one element, with a threshold).
- `Start Screen Recording` / `Stop Screen Recording` (Android, adb screenrecord).
- README: where each `maestro` CLI subcommand and flow command is covered, or why not.
### Fixed
- A Maestro call that outlives the client's wait restarts the server instead of leaving it busy.
  Waits and scrolls get their own timeout plus a minute; Run Flow files and directories an hour.
- Swipe and Swipe By Percent read a bare number as milliseconds, like AppiumLibrary (it was seconds).
- Run Flow with a `.yaml`/`.yml` path or a directory that doesn't exist fails with "not found"
  instead of a YAML parse error.
- Stop Screen Recording stops only its own recording, and fails with a message when adb hangs.
### Changed
- Licence: MIT (was proprietary). The `Private :: Do Not Upload` classifier is gone.
- CI: every pipeline builds the package and runs `twine check --strict`; a version tag also
  uploads to PyPI when the `PYPI_TOKEN` variable is set, after the project registry upload.
### Notes
- `maestro mcp` reinstalls Maestro's driver app once per process (hard-coded in Maestro); the
  library keeps one process per run.

## [0.1.2] - 2026-10-07
### Security
- Minimum versions raised to the latest releases: robotframework 7.5, robotframework-pythonlibcore
  4.6.0; build backend setuptools 84 (past PYSEC-2026-3447). CI upgrades pip and setuptools
  before installing, and pins build >= 1.6.1 and twine >= 7.0.0 for publishing.

## [0.1.1] - 2026-10-07
### Fixed
- CI: pip-audit checks the package's declared dependencies, not the CI image's tools.
  0.1.0 was tagged but never published, because that check failed.

## [0.1.0] - 2026-10-07
### Added
- MaestroLibrary: Robot Framework keywords over `maestro mcp` (stdio), with AppiumLibrary's
  keyword names, arguments and `strategy=value` locators.
- Keyword groups: application management (including `Run Flow` and `Execute Adb Shell`),
  element (Should/Get on the settled screen; `Expect Element`/`Expect Text`), waiting, touch,
  key events (`Press Key`, `Press Keycode`), screenshots, run on failure.
- Import arguments: `timeout`, `run_on_failure`, `device`, `maestro`, `speed`.
- `Is Keyboard Shown`.
### Differences from Maestro's own behaviour
- `Open Application` waits for the app's window (Android, adb), like Appium's appWaitActivity.
- `Hide Keyboard` does nothing when no keyboard is shown; Maestro's Android hideKeyboard
  always sends Back.
