#!/usr/bin/env python3
"""Generate the Spheradian-Workstation Cinnamon, GTK3, GTK4, and Metacity theme."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_TOKENS = ROOT / "tokens" / "spheradian-workstation.json"
DEFAULT_OUTPUT = ROOT / "dist" / "Spheradian-Workstation"


def load_tokens(path: Path) -> dict[str, Any]:
    """Load and return the design tokens dictionary from JSON."""
    return json.loads(path.read_text(encoding="utf-8"))


def _render_index_theme(tokens: dict[str, Any]) -> str:
    name = tokens["name"]
    desc = tokens["description"]
    return f"""[Desktop Entry]
Name={name}
Type=X-GNOME-Metatheme
Comment={desc}
Encoding=UTF-8

[X-GNOME-Metatheme]
GtkTheme={name}
MetacityTheme={name}
IconTheme=Yaru-dark
CursorTheme=Yaru
CursorSize=24
"""


def _render_cinnamon_css(tokens: dict[str, Any]) -> str:
    p = tokens["palette"]
    g = tokens["geometry"]
    t = tokens["typography"]
    d = tokens["trustDomains"]
    motion = f"{g['motionMs']}ms"
    r_sm = f"{g['radiusSmPx']}px"
    r_md = f"{g['radiusMdPx']}px"

    return f"""/* Spheradian-Workstation Cinnamon Theme (auto-generated from tokens) */

stage {{
    font-family: {t["uiFont"]};
    font-size: 9.5pt;
    color: {p["textPrimary"]};
}}

/* --- Top Orientation Strip & Panels --- */
.panel-top,
.panel-bottom,
.panel-left,
.panel-right {{
    color: {p["textPrimary"]};
    background-color: {p["bgPanelAlpha"]};
    font-size: 9.5pt;
    padding: 0 4px;
}}

.panel-top {{
    border-bottom: 1px solid {p["line"]};
}}

.panel-bottom {{
    border-top: 1px solid {p["line"]};
}}

.panel-button {{
    -natural-hpadding: 8px;
    -minimum-hpadding: 4px;
    color: {p["textPrimary"]};
    transition-duration: {motion};
}}

.panel-button:hover {{
    background-color: {p["bgElevated"]};
    color: {p["accentCyan"]};
}}

.panel-status-button {{
    -natural-hpadding: 6px;
    -minimum-hpadding: 4px;
    color: {p["textMuted"]};
}}

.panel-status-button:hover {{
    color: {p["textPrimary"]};
}}

/* --- Grouped Window List (Planisphere Taskbar Strip) --- */
.grouped-window-list-item-box {{
    color: {p["textMuted"]};
    background-color: transparent;
    border-bottom: 2px solid transparent;
    padding: 0 8px;
    margin: 2px 2px;
    border-radius: {r_sm};
    transition-duration: {motion};
}}

.grouped-window-list-item-box:hover {{
    background-color: {p["bgElevated"]};
    color: {p["textPrimary"]};
}}

.grouped-window-list-item-box:active,
.grouped-window-list-item-box:checked {{
    background-color: {p["bgElevated"]};
    color: {p["textPrimary"]};
    border-bottom: 2px solid {p["accentCyan"]};
}}

.grouped-window-list-item-box:focus {{
    border-bottom: 2px solid {p["accentBlue"]};
}}

.grouped-window-list-item-demands-attention {{
    background-color: rgba(246, 196, 69, 0.18);
    border-bottom: 2px solid {p["warnAmber"]};
    color: {p["warnAmber"]};
}}

.grouped-window-list-badge {{
    background-color: {p["accentCyan"]};
    color: {p["bgCanvas"]};
    border-radius: 999px;
    font-family: {t["monoFont"]};
    font-weight: 700;
    font-size: 7.5pt;
}}

/* --- Popup Menus & Context Menus (Workstation OS Sharp Hairlines) --- */
.popup-menu-boxpointer {{
    -arrow-border-radius: {r_md};
    -arrow-background-color: {p["bgPanel"]};
    -arrow-border-width: 1px;
    -arrow-border-color: {p["line"]};
    -arrow-base: 16px;
    -arrow-rise: 8px;
}}

.popup-menu,
.popup-menu-content,
.menu {{
    color: {p["textPrimary"]};
    background-color: {p["bgPanel"]};
    border: 1px solid {p["line"]};
    border-radius: {r_md};
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.55);
}}

.popup-menu-item {{
    padding: 6px 14px;
    spacing: 10px;
    border-left: 2px solid transparent;
    transition-duration: {motion};
}}

.popup-menu-item:active {{
    background-color: {p["bgElevated"]};
    color: {p["textPrimary"]};
    border-left: 2px solid {p["accentCyan"]};
}}

.popup-separator-menu-item {{
    -gradient-height: 1px;
    -gradient-start: {p["line"]};
    -gradient-end: {p["line"]};
    height: 1px;
    margin: 4px 8px;
}}

/* --- App Launcher / Menu --- */
.menu-favorites-box {{
    background-color: {p["bgCanvas"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    padding: 6px;
}}

.menu-applications-inner-box,
.menu-applications-outer-box {{
    padding: 8px;
}}

.menu-category-button,
.menu-application-button {{
    padding: 6px 10px;
    border-radius: {r_sm};
    border-left: 2px solid transparent;
}}

.menu-category-button-selected,
.menu-application-button-selected {{
    background-color: {p["bgElevated"]};
    color: {p["textPrimary"]};
    border-left: 2px solid {p["accentCyan"]};
}}

.menu-search-entry-icon {{
    icon-size: 16px;
    color: {p["accentCyan"]};
}}

StEntry {{
    background-color: {p["bgCanvas"]};
    color: {p["textPrimary"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    padding: 6px 10px;
    selection-background-color: {p["accentBlue"]};
    selected-color: {p["textPrimary"]};
}}

StEntry:focus {{
    border: 1px solid {p["accentCyan"]};
}}

/* --- Notifications & OSD --- */
#notification {{
    background-color: {p["bgPanel"]};
    border: 1px solid {p["line"]};
    border-left: 3px solid {p["accentCyan"]};
    border-radius: {r_md};
    padding: 10px 14px;
    color: {p["textPrimary"]};
}}

#notification.critical {{
    border-left: 3px solid {d["DisposableRed"]["hex"]};
}}

.osd-window {{
    background-color: {p["bgPanelAlpha"]};
    border: 1px solid {p["line"]};
    border-radius: {r_md};
    padding: 16px;
    color: {p["textPrimary"]};
}}

/* --- Alt-Tab & Expo / Overview --- */
#altTabPopup {{
    padding: 8px;
    spacing: 12px;
}}

.switcher-list {{
    background-color: {p["bgPanelAlpha"]};
    border: 1px solid {p["accentCyan"]};
    border-radius: {r_md};
    padding: 14px;
    color: {p["textPrimary"]};
}}

.switcher-list .item-box {{
    padding: 8px;
    border-radius: {r_sm};
    border: 1px solid transparent;
}}

.switcher-list .item-box:selected {{
    background-color: {p["bgElevated"]};
    border: 1px solid {p["accentBlue"]};
}}

.expo-background,
.overview-background {{
    background-color: {p["bgCanvas"]};
}}

.workspace-osd {{
    background-color: {p["bgPanelAlpha"]};
    border: 1px solid {p["accentCyan"]};
    border-radius: {r_md};
    padding: 10px 18px;
    font-family: {t["monoFont"]};
    font-weight: 600;
    color: {p["textPrimary"]};
}}

.window-caption {{
    background-color: {p["bgPanelAlpha"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    padding: 4px 10px;
    color: {p["textPrimary"]};
}}

.window-caption:focus {{
    border: 1px solid {p["accentCyan"]};
}}

/* --- Tooltip --- */
#Tooltip {{
    background-color: {p["bgCanvas"]};
    border: 1px solid {p["accentCyan"]};
    border-radius: {r_sm};
    padding: 4px 8px;
    color: {p["textPrimary"]};
    font-family: {t["monoFont"]};
    font-size: 8.5pt;
}}
"""


def _render_gtk_css(tokens: dict[str, Any], is_gtk4: bool = False) -> str:
    p = tokens["palette"]
    g = tokens["geometry"]
    d = tokens["trustDomains"]
    r_sm = f"{g['radiusSmPx']}px"
    r_md = f"{g['radiusMdPx']}px"

    nemo_block = ""
    if not is_gtk4:
        nemo_block = f"""
/* --- Nemo File Manager (Workstation OS Dossier Explorer) --- */
NemoWindow .sidebar,
NemoPlacesSidebar {{
    background-color: {p["bgCanvas"]};
    border-right: 1px solid {p["line"]};
    color: {p["textMuted"]};
}}

NemoWindow .sidebar row:selected {{
    background-color: {p["bgElevated"]};
    color: {p["accentCyan"]};
    border-left: 2px solid {p["accentCyan"]};
}}

NemoWindow .nemo-window-pane widget.entry,
NemoPathBar button {{
    background-color: {p["bgPanel"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    color: {p["textPrimary"]};
}}

NemoPathBar button:checked {{
    background-color: {p["bgElevated"]};
    border-color: {p["accentCyan"]};
    color: {p["accentCyan"]};
}}
"""

    return f"""/* Spheradian-Workstation GTK{"4" if is_gtk4 else "3"} Theme (auto-generated) */

@define-color theme_bg_color {p["bgCanvas"]};
@define-color theme_fg_color {p["textPrimary"]};
@define-color theme_base_color {p["bgPanel"]};
@define-color theme_text_color {p["textPrimary"]};
@define-color theme_selected_bg_color {p["bgElevated"]};
@define-color theme_selected_fg_color {p["textPrimary"]};
@define-color insensitive_bg_color {p["bgCanvas"]};
@define-color insensitive_fg_color {p["textMuted"]};
@define-color borders {p["line"]};
@define-color accent_color {p["accentCyan"]};
@define-color accent_bg_color {p["bgElevated"]};
@define-color accent_fg_color {p["accentCyan"]};
@define-color warning_color {p["warnAmber"]};
@define-color error_color {d["DisposableRed"]["hex"]};
@define-color success_color {d["TrustedWork"]["hex"]};

window,
.background {{
    background-color: {p["bgCanvas"]};
    color: {p["textPrimary"]};
}}

headerbar,
.titlebar {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border-bottom: 1px solid {p["line"]};
    box-shadow: none;
    min-height: 36px;
}}

headerbar:backdrop,
.titlebar:backdrop {{
    background-color: {p["bgCanvas"]};
    color: {p["textMuted"]};
}}

button {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    box-shadow: none;
    padding: 5px 10px;
}}

button:hover {{
    background-color: {p["bgElevated"]};
    border-color: {p["accentCyan"]};
}}

button:checked,
button.suggested-action {{
    background-color: {p["bgElevated"]};
    border-color: {p["accentCyan"]};
    color: {p["accentCyan"]};
}}

entry,
spinbutton {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border: 1px solid {p["line"]};
    border-radius: {r_sm};
    caret-color: {p["accentCyan"]};
}}

entry:focus,
spinbutton:focus {{
    border-color: {p["accentCyan"]};
}}

notebook header {{
    background-color: {p["bgCanvas"]};
    border-bottom: 1px solid {p["line"]};
}}

notebook tab {{
    background-color: {p["bgCanvas"]};
    color: {p["textMuted"]};
    border: 1px solid transparent;
    padding: 6px 12px;
}}

notebook tab:checked {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border-bottom: 2px solid {p["accentCyan"]};
}}

treeview.view,
list,
.view {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
}}

treeview.view:selected,
row:selected {{
    background-color: {p["bgElevated"]};
    color: {p["textPrimary"]};
}}

popover,
popover.background,
menu,
.menu {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border: 1px solid {p["line"]};
    border-radius: {r_md};
    padding: 4px;
}}

menubar,
.menubar {{
    background-color: {p["bgPanel"]};
    color: {p["textPrimary"]};
    border-bottom: 1px solid {p["line"]};
    padding: 2px 6px;
}}

menubar > menuitem,
.menubar > menuitem {{
    padding: 5px 10px;
    margin: 0 2px;
    border-radius: {r_sm};
}}

menubar > menuitem:hover,
.menubar > menuitem:hover {{
    background-color: {p["bgElevated"]};
    color: {p["accentCyan"]};
}}

menu menuitem,
.menu menuitem,
popover modelbutton {{
    padding: 6px 14px;
    min-height: 24px;
    border-radius: {r_sm};
}}

menuitem:hover,
modelbutton:hover {{
    background-color: {p["bgElevated"]};
    color: {p["accentCyan"]};
}}

scrollbar slider {{
    background-color: {p["line"]};
    border-radius: 999px;
    min-width: 6px;
    min-height: 6px;
}}

scrollbar slider:hover {{
    background-color: {p["accentCyan"]};
}}

paned > separator {{
    background-color: {p["line"]};
    min-width: 1px;
    min-height: 1px;
}}
{nemo_block}
"""


def _render_metacity_xml(tokens: dict[str, Any]) -> str:
    p = tokens["palette"]
    d = tokens["trustDomains"]
    return f"""<?xml version="1.0"?>
<metacity_theme>
  <info>
    <name>{tokens["name"]}</name>
    <author>Spheradian</author>
    <copyright>Apache-2.0</copyright>
    <date>2026</date>
    <description>{tokens["description"]}</description>
  </info>

  <frame_geometry name="normal" title_scale="medium" rounded_top_left="false" rounded_top_right="false">
    <distance name="left_width" value="2"/>
    <distance name="right_width" value="2"/>
    <distance name="bottom_height" value="2"/>
    <distance name="left_titlebar_edge" value="8"/>
    <distance name="right_titlebar_edge" value="8"/>
    <distance name="title_vertical_pad" value="6"/>
    <border name="title_border" left="4" right="4" top="4" bottom="4"/>
    <border name="button_border" left="2" right="2" top="2" bottom="2"/>
    <distance name="button_width" value="20"/>
    <distance name="button_height" value="20"/>
  </frame_geometry>

  <draw_ops name="draw_frame_focused">
    <rectangle color="{p["bgPanel"]}" filled="true" x="0" y="0" width="width" height="height"/>
    <rectangle color="{p["line"]}" filled="false" x="0" y="0" width="width - 1" height="height - 1"/>
    <line color="{p["accentCyan"]}" x1="0" y1="0" x2="width" y2="0" width="2"/>
    <line color="{p["line"]}" x1="0" y1="top_height - 1" x2="width" y2="top_height - 1" width="1"/>
  </draw_ops>

  <draw_ops name="draw_frame_unfocused">
    <rectangle color="{p["bgCanvas"]}" filled="true" x="0" y="0" width="width" height="height"/>
    <rectangle color="{p["line"]}" filled="false" x="0" y="0" width="width - 1" height="height - 1"/>
  </draw_ops>

  <draw_ops name="draw_title_focused">
    <title color="{p["textPrimary"]}" x="(width - title_width) / 2 `max` 8" y="(height - title_height) / 2"/>
  </draw_ops>

  <draw_ops name="draw_title_unfocused">
    <title color="{p["textMuted"]}" x="(width - title_width) / 2 `max` 8" y="(height - title_height) / 2"/>
  </draw_ops>

  <draw_ops name="close_normal">
    <line color="{p["textMuted"]}" x1="5" y1="5" x2="width - 6" y2="height - 6" width="1"/>
    <line color="{p["textMuted"]}" x1="width - 6" y1="5" x2="5" y2="height - 6" width="1"/>
  </draw_ops>
  <draw_ops name="close_prelight">
    <rectangle color="{d["DisposableRed"]["hex"]}" filled="true" x="1" y="1" width="width - 2" height="height - 2"/>
    <line color="{p["textPrimary"]}" x1="5" y1="5" x2="width - 6" y2="height - 6" width="2"/>
    <line color="{p["textPrimary"]}" x1="width - 6" y1="5" x2="5" y2="height - 6" width="2"/>
  </draw_ops>

  <draw_ops name="max_normal">
    <rectangle color="{p["textMuted"]}" filled="false" x="5" y="5" width="width - 11" height="height - 11"/>
  </draw_ops>
  <draw_ops name="max_prelight">
    <rectangle color="{p["bgElevated"]}" filled="true" x="1" y="1" width="width - 2" height="height - 2"/>
    <rectangle color="{p["accentCyan"]}" filled="false" x="5" y="5" width="width - 11" height="height - 11"/>
  </draw_ops>

  <draw_ops name="min_normal">
    <line color="{p["textMuted"]}" x1="5" y1="height - 6" x2="width - 6" y2="height - 6" width="1"/>
  </draw_ops>
  <draw_ops name="min_prelight">
    <rectangle color="{p["bgElevated"]}" filled="true" x="1" y="1" width="width - 2" height="height - 2"/>
    <line color="{p["accentCyan"]}" x1="5" y1="height - 6" x2="width - 6" y2="height - 6" width="2"/>
  </draw_ops>

  <frame_style name="focused" geometry="normal">
    <piece position="entire_background" draw_ops="draw_frame_focused"/>
    <piece position="title" draw_ops="draw_title_focused"/>
    <button function="close" state="normal" draw_ops="close_normal"/>
    <button function="close" state="prelight" draw_ops="close_prelight"/>
    <button function="close" state="pressed" draw_ops="close_prelight"/>
    <button function="maximize" state="normal" draw_ops="max_normal"/>
    <button function="maximize" state="prelight" draw_ops="max_prelight"/>
    <button function="maximize" state="pressed" draw_ops="max_prelight"/>
    <button function="minimize" state="normal" draw_ops="min_normal"/>
    <button function="minimize" state="prelight" draw_ops="min_prelight"/>
    <button function="minimize" state="pressed" draw_ops="min_prelight"/>
  </frame_style>

  <frame_style name="unfocused" geometry="normal">
    <piece position="entire_background" draw_ops="draw_frame_unfocused"/>
    <piece position="title" draw_ops="draw_title_unfocused"/>
    <button function="close" state="normal" draw_ops="close_normal"/>
    <button function="close" state="prelight" draw_ops="close_prelight"/>
    <button function="close" state="pressed" draw_ops="close_prelight"/>
    <button function="maximize" state="normal" draw_ops="max_normal"/>
    <button function="maximize" state="prelight" draw_ops="max_prelight"/>
    <button function="maximize" state="pressed" draw_ops="max_prelight"/>
    <button function="minimize" state="normal" draw_ops="min_normal"/>
    <button function="minimize" state="prelight" draw_ops="min_prelight"/>
    <button function="minimize" state="pressed" draw_ops="min_prelight"/>
  </frame_style>

  <frame_style_set name="normal">
    <frame focus="yes" state="normal" resize="both" style="focused"/>
    <frame focus="no" state="normal" resize="both" style="unfocused"/>
    <frame focus="yes" state="maximized" style="focused"/>
    <frame focus="no" state="maximized" style="unfocused"/>
    <frame focus="yes" state="shaded" style="focused"/>
    <frame focus="no" state="shaded" style="unfocused"/>
    <frame focus="yes" state="maximized_and_shaded" style="focused"/>
    <frame focus="no" state="maximized_and_shaded" style="unfocused"/>
  </frame_style_set>

  <window type="normal" style_set="normal"/>
  <window type="dialog" style_set="normal"/>
  <window type="modal_dialog" style_set="normal"/>
  <window type="utility" style_set="normal"/>
</metacity_theme>
"""


def _render_wallpaper_svg(tokens: dict[str, Any]) -> str:
    p = tokens["palette"]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="1920" height="1080">
  <defs>
    <radialGradient id="zenith" cx="50%" cy="45%" r="65%">
      <stop offset="0%" stop-color="#162447"/>
      <stop offset="60%" stop-color="{p["bgCanvas"]}"/>
      <stop offset="100%" stop-color="#060913"/>
    </radialGradient>
    <pattern id="grid" width="64" height="64" patternUnits="userSpaceOnUse">
      <path d="M 64 0 L 0 0 0 64" fill="none" stroke="{p["line"]}" stroke-width="1" stroke-opacity="0.38"/>
    </pattern>
  </defs>

  <rect width="1920" height="1080" fill="url(#zenith)"/>
  <rect width="1920" height="1080" fill="url(#grid)"/>

  <!-- Geodesic / Planisphere Reticle -->
  <g transform="translate(960,540)" fill="none">
    <circle r="340" stroke="{p["line"]}" stroke-width="1.2" stroke-opacity="0.7"/>
    <circle r="240" stroke="{p["accentBlue"]}" stroke-width="1" stroke-opacity="0.35" stroke-dasharray="6 6"/>
    <circle r="140" stroke="{p["accentCyan"]}" stroke-width="1.2" stroke-opacity="0.45"/>
    <circle r="6" fill="{p["accentCyan"]}" fill-opacity="0.7"/>
    <line x1="-380" y1="0" x2="380" y2="0" stroke="{p["line"]}" stroke-width="1" stroke-opacity="0.55"/>
    <line x1="0" y1="-380" x2="0" y2="380" stroke="{p["line"]}" stroke-width="1" stroke-opacity="0.55"/>
    <ellipse rx="340" ry="120" stroke="{p["accentCyan"]}" stroke-width="1" stroke-opacity="0.22"/>
    <ellipse rx="120" ry="340" stroke="{p["accentCyan"]}" stroke-width="1" stroke-opacity="0.22"/>
  </g>

  <!-- Workstation OS Corner Brackets -->
  <g stroke="{p["accentCyan"]}" stroke-width="2" stroke-opacity="0.55" fill="none">
    <path d="M 32 72 L 32 52 L 52 52"/>
    <path d="M 1888 72 L 1888 52 L 1868 52"/>
    <path d="M 32 1028 L 32 1048 L 52 1048"/>
    <path d="M 1888 1028 L 1888 1048 L 1868 1048"/>
  </g>

  <text x="56" y="1044" fill="{p["textMuted"]}" fill-opacity="0.65"
        font-family="JetBrains Mono, Ubuntu Mono, monospace" font-size="13" letter-spacing="2">
    SPHERADIAN // WORKSTATION OS  ·  4π STERADIANS
  </text>
</svg>
"""


def build_theme(tokens_path: Path = DEFAULT_TOKENS, output_dir: Path = DEFAULT_OUTPUT) -> Path:
    """Build the complete Cinnamon/GTK/Metacity theme directory from design tokens."""
    tokens = load_tokens(tokens_path)

    files = {
        output_dir / "index.theme": _render_index_theme(tokens),
        output_dir / "cinnamon" / "cinnamon.css": _render_cinnamon_css(tokens),
        output_dir / "gtk-3.0" / "gtk.css": _render_gtk_css(tokens, is_gtk4=False),
        output_dir / "gtk-4.0" / "gtk.css": _render_gtk_css(tokens, is_gtk4=True),
        output_dir / "metacity-1" / "metacity-theme-3.xml": _render_metacity_xml(tokens),
        output_dir / "wallpaper.svg": _render_wallpaper_svg(tokens),
    }

    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")

    svg_path = output_dir / "wallpaper.svg"
    png_path = output_dir / "wallpaper.png"
    try:
        import gi

        gi.require_version("GdkPixbuf", "2.0")
        from gi.repository import GdkPixbuf

        pixbuf = GdkPixbuf.Pixbuf.new_from_file_at_scale(str(svg_path), 1920, 1080, False)
        if pixbuf is not None:
            pixbuf.savev(str(png_path), "png", [], [])
    except Exception:  # noqa: S110
        pass

    return output_dir


def main() -> None:
    parser = argparse.ArgumentParser(description="Build Spheradian-Workstation Cinnamon theme.")
    parser.add_argument("--tokens", type=Path, default=DEFAULT_TOKENS)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    out = build_theme(args.tokens, args.output)
    print(f"Built theme at {out}")


if __name__ == "__main__":
    main()
