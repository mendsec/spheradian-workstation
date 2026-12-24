# Changelog

All notable changes to **Spheradian Workstation** are documented in this file.
Versioning follows [Semantic Versioning](https://semver.org/) and advances only when milestone exit gates in [`docs/00-VISION-AND-ROADMAP.md`](docs/00-VISION-AND-ROADMAP.md) are met.

## [Unreleased]
### Added
- `LICENSE` (Apache-2.0), and `patches/niri/LICENSE` (GPL-3.0) for the `niri` patches.
- Rust patch `patches/niri/0001-hot-edge-panning.patch` for `niri` (`<= 4 px` left/right hot-edge horizontal ribbon panning).
- Spheradian GLSL warp/teleport shaders (`window-open` `140 ms`, `window-close` `120 ms`) in `niri/config.kdl`.
- ChromeOS-inspired bottom Shelf (`waybar`) with `⚙ LAYOUT` options menu (`scripts/layout-menu.sh`) and interactive Trust Domain switcher (`scripts/domain-switcher.sh`).
- Workstation OS `foot` terminal palette (`niri/foot/foot.ini`).
- MRU Window Switcher (`scripts/window_switcher.py` bound to `Alt+Tab` / `Super+Tab`, `CMP-03`).
- Complete 2D Planisphere design, architecture, UI/UX, and least-privilege security documentation (`docs/00..04`).
- `VERSION` (`0.1.0-alpha.1`), `SECURITY.md`, `pyproject.toml`, `.pre-commit-config.yaml`, and gated CI/Release GitHub Actions workflows.

### Changed
- The test VM accepts SSH only from the local machine and only with its own key, `sudo` asks for a password created per VM, and the VM user is no longer in the `input` and `admin` groups. Existing VMs must be recreated to get the new login.

## [0.1.0-alpha.1] - 2026-12-06
### Added
- Design tokens (`tokens/spheradian-workstation.json`) synchronized with Spheradian `15-visual-system.md` + Workstation OS FUI.
- Theme generator (`scripts/build_theme.py`) for GTK3, GTK4, Cinnamon, Metacity, and `wallpaper.svg`.
- Niri (`v26.04`) Planisphere configuration (`niri/config.kdl`) with `br` `pc105` keymap, `Alt`/`Super`/`F1`/`F2` bindings, and Trust Domain borders.
- Waybar, Fuzzel, and Mako Workstation OS configurations.
- Isolated Debian 13 (`trixie`) QEMU/KVM VM lab (`vm/`) with SDL2 GL (`--gl`) and Podman Niri builder (`vm/build-niri-trixie.sh`).
