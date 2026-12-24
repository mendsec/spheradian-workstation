#!/usr/bin/env python3
"""Spheradian CMP-03 MRU Window Switcher for Niri + Fuzzel."""

from __future__ import annotations

import json
import re
import shutil
import subprocess  # noqa: S404
from typing import Any

ID_RE = re.compile(r"\(id:(\d+)\)\s*$")


def domain_motif_for_app(app_id: str) -> str:
    """Return the Spheradian Trust Domain motif for a given Wayland app_id."""
    lowered = (app_id or "").lower()
    if any(k in lowered for k in ("keepass", "bitwarden", "vault", "gpg")):
        return "★"
    if any(k in lowered for k in ("firefox", "chromium", "chrome", "brave")):
        return "◆"
    if any(k in lowered for k in ("nemo", "nautilus", "thunar", "files")):
        return "●"
    return "■"


def _mru_key(win: dict[str, Any]) -> tuple[int, int, int]:
    ts = win.get("focus_timestamp") or {}
    return (
        0 if win.get("is_focused") else 1,
        int(ts.get("secs", 0)),
        int(ts.get("nanos", 0)),
    )


def format_window_entries(
    windows: list[dict[str, Any]],
    workspaces: list[dict[str, Any]],
) -> list[str]:
    """Format Niri windows sorted by MRU (most recent unfocused first)."""
    ws_idx = {ws["id"]: ws.get("idx", 1) for ws in workspaces if "id" in ws}
    ordered = sorted(windows, key=_mru_key, reverse=True)
    entries: list[str] = []
    for win in ordered:
        wid = win.get("id")
        if wid is None:
            continue
        galaxy = ws_idx.get(win.get("workspace_id"), 1)
        app_id = win.get("app_id") or "app"
        title = (win.get("title") or app_id).replace("\n", " ")[:48]
        motif = domain_motif_for_app(app_id)
        entries.append(f"[G{galaxy}] {motif} {app_id} — {title}  (id:{wid})")
    return entries


def parse_selected_window_id(line: str) -> int | None:
    """Extract the numeric Niri window ID from a formatted switcher line."""
    match = ID_RE.search(line.strip())
    return int(match.group(1)) if match else None


def main() -> None:
    niri_bin = shutil.which("niri") or "/usr/local/bin/niri"
    fuzzel_bin = shutil.which("fuzzel") or "/usr/bin/fuzzel"

    win_raw = subprocess.check_output([niri_bin, "msg", "-j", "windows"], text=True)  # noqa: S603
    ws_raw = subprocess.check_output([niri_bin, "msg", "-j", "workspaces"], text=True)  # noqa: S603
    entries = format_window_entries(json.loads(win_raw), json.loads(ws_raw))
    if not entries:
        return

    proc = subprocess.run(  # noqa: S603
        [fuzzel_bin, "--dmenu", "--prompt=⌘ Switch ❯ "],
        input="\n".join(entries),
        text=True,
        capture_output=True,
        check=False,
    )
    if proc.returncode != 0:
        return

    wid = parse_selected_window_id(proc.stdout)
    if wid is not None:
        subprocess.run([niri_bin, "msg", "action", "focus-window", "--id", str(wid)], check=False)  # noqa: S603


if __name__ == "__main__":
    main()
