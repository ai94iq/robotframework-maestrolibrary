import json
import os

from robot.api import logger
from robotlibcore import keyword


def _node(node):
    attrs = node.get("attributes") if isinstance(node.get("attributes"), dict) else node
    rid = attrs.get("rid") or attrs.get("resource-id") or ""
    text = attrs.get("a11y") or attrs.get("txt") or attrs.get("text") or attrs.get("accessibilityText") or ""
    cls = attrs.get("cls") or attrs.get("class") or ""
    return cls, text.split("\n")[0], rid


def items(tree):
    """Flattens a screen tree to ``("id", rid)`` and ``(class, text)`` pairs; bounds are left out."""
    out = []

    def walk(node):
        if isinstance(node, list):
            for child in node:
                walk(child)
        elif isinstance(node, dict):
            cls, text, rid = _node(node)
            if rid:
                out.append(("id", rid))
            if text or cls:
                out.append((cls or "node", text))
            for key in ("c", "children"):
                walk(node.get(key) or [])

    walk(tree)
    return out


def diff(baseline, live):
    """Returns the ``(added, removed, renamed)`` entries of `live` against `baseline`."""
    base, now = items(baseline), items(live)
    removed = [x for x in base if x not in now]
    added = [x for x in now if x not in base]
    renamed = []
    for old in list(removed):
        if old[0] == "id":
            continue
        for new in added:
            if new[0] == old[0]:
                renamed.append((old, new))
                removed.remove(old)
                added.remove(new)
                break
    return added, removed, renamed


def describe(added, removed, renamed):
    lines = [f"added {x[0]}: {x[1]!r}" for x in added]
    lines += [f"removed {x[0]}: {x[1]!r}" for x in removed]
    lines += [f"renamed {o[0]}: {o[1]!r} -> {n[1]!r}" for o, n in renamed]
    return "\n".join(lines)


class UiDiffKeywords:
    def __init__(self, lib):
        self.lib = lib

    @keyword
    def save_source(self, path: str) -> str:
        """Writes the current screen's view hierarchy (as `Get Source` returns it) to `path`.

        Creates missing folders and returns the absolute path.

        | `Save Source` | docs/ui-baseline/login.hierarchy.json |
        """
        return self._write(path, self.lib.screen())

    @keyword
    def source_should_match_baseline(self, baseline: str, update: bool = False):
        """Fails when the screen differs from the view hierarchy saved at `baseline`.

        Compares resource ids, texts and classes and ignores bounds. The failure lists every
        added, removed and renamed entry. The baseline is written, and the keyword passes, when
        the file does not exist yet or `update` is true. `baseline` may also be a
        ``maestro hierarchy`` JSON file.

        | `Source Should Match Baseline` | docs/ui-baseline/login.hierarchy.json |
        | `Source Should Match Baseline` | docs/ui-baseline/login.hierarchy.json | update=True |
        """
        live = self.lib.screen()
        if update or not os.path.isfile(baseline):
            path = self._write(baseline, live)
            logger.info(f"Baseline written to {path}")
            return
        with open(baseline, encoding="utf-8") as f:
            parts = diff(json.load(f), live)
        if any(parts):
            raise AssertionError(f"The screen differs from baseline '{baseline}':\n{describe(*parts)}")

    @staticmethod
    def _write(path, tree):
        path = os.path.abspath(path)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(tree, f, indent=1)
        return path
