# Maestro CLI coverage

The library talks to `maestro mcp`. What the other `maestro` subcommands do, and where it lives here:

| `maestro` | Here |
|---|---|
| `test` (flows, tags, `-e`) | `Run Flow` |
| `print-hierarchy`, `query` | `Get Source`, `Get Text`, `Get Element Attribute`, the Should keywords |
| `list-devices` | the `device` import argument; the first connected device by default |
| `record` | `Start/Stop Screen Recording` (adb `screenrecord` on Android, `simctl recordVideo` on iOS; not `maestro record`) |
| `check-syntax` | not called; `Run Flow` fails with Maestro's own error. A `runFlow` to a file that does not exist fails the run ("Invalid File Path", measured on 2.13.0) |
| `start-device` | not a test step: boot the emulator before the run, e.g. `maestro start-device --platform android` in CI |
| `studio`, `chat`, `driver`, `cloud`, `login`, ... | interactive or Maestro Cloud tools, not used |

Flow commands without a keyword, still reachable with `Run Flow`: the AI assertions (need a
Maestro Cloud key), `repeat`/`retry` (use Robot's FOR and `Wait Until Keyword Succeeds`),
`runScript`/`evalScript`, `retryTapIfNoChange: false` on a tap (the `Tap` keyword leaves Maestro's own
retry as it is), `toggleAirplaneMode`, `toggleDarkMode`/`assertDarkMode`/`assertLightMode` (measured on
2.13.0), `clearKeychain` (iOS), `doubleTapOn`, and a `setClipboard` that is not followed by `pasteText`.

Flow commands with a keyword: `swipe` from a point inside an element (`Swipe From Element`), `tapOn` with a
`point` inside an element (`Tap Element At`), `inputRandom*` (`Input Random`), `setClipboard` plus
`pasteText` (`Paste Text`, one call, because the clipboard does not last across calls). Maestro 2.13.0
rejects `relativePoint` (`Unknown Property`); the element `point` is the form that works, checked on the
emulator.

Each `maestro mcp` process reinstalls Maestro's driver app on the device once, when it first
connects (Maestro hard-codes it). The library keeps one process for the whole run.

Tip: to let a coding agent look at the app while you write tests, register the same server with
it, e.g. `claude mcp add maestro -- maestro mcp` for Claude Code. It opens its own session on
the device, so keep it idle while a Robot run is going.
