# Spheradian Workstation

> **Daily-driver desktop lab bridging Rudy Pagnel's *Workstation OS* FUI aesthetic with [Spheradian](https://github.com/spheradian/spheradian) Planisphere & Trust Domain workflows — powered by Niri (Wayland) and Cinnamon (GTK/X11).**

## Stack

1. **Niri (Primary Wayland / Planisphere Shell):**
   - Scrollable-tiling horizontal ribbon + vertical **Galaxies** (workspaces) + native **Overview** (`F2` / `Super+O`) + hotkey overlay (`F1`).
   - Compositor-drawn **Trust Domain** window borders (`#2EFF85` `TrustedWork`, `#24C7FF` `IsolatedApp`, `#FFAD1F` `UntrustedNet`).
   - **Waybar** (`36 px` Top Orientation Strip), **Fuzzel** (*command palette*), **Mako** (notifications), and **Swaybg** (geodesic reticle wallpaper).

2. **Workstation OS Visual System (`Spheradian-Workstation` theme):**
   - Deep obsidian/slate dark mode (`#0B1020` canvas, `#141B2D` panels, `1 px` `#23304D` hairlines, `#4FD1C5` / `#4C8DFF` accents) synchronized with [`15-visual-system.md`](https://github.com/spheradian/spheradian/blob/main/docs/design/15-visual-system.md).
   - Complete **GTK3 / GTK4 / Cinnamon / Metacity** theme generated from [`tokens/spheradian-workstation.json`](tokens/spheradian-workstation.json).
   - Cinnamon HUD applet (`spheradian-hud@spheradian.org`) and telemetry desklet (`workstation-telemetry@spheradian.org`).

3. **Isolated QEMU/KVM Test Lab (`vm/`):**
   - Debian 13 (`trixie`) persistent QCOW2 VM provisioned via `cloud-init`, with Podman-compiled `niri v26.04` and SDL2 OpenGL (`--gl`) support.

## Quick Start

```sh
# Build theme and run tests
python3 scripts/build_theme.py
python3 -m unittest discover -s tests -v

# Launch isolated Debian Trixie test VM (Niri Wayland with SDL2 GL)
./vm/setup-vm.sh
./vm/run-vm.sh --gl

# Connect to it (setup-vm.sh creates a key and a password for each VM)
ssh -i ~/VMs/spheradian-test/id_ed25519 -p 2222 spheradian@127.0.0.1
```

To apply the GTK/Cinnamon theme on a host Cinnamon session (with automatic `dconf` backup & rollback):

```sh
./scripts/apply.sh
./scripts/restore.sh   # revert
```

## License

Apache-2.0; see [LICENSE](LICENSE). The patches in `patches/niri/` modify [niri](https://github.com/niri-wm/niri) and are under GPL-3.0 instead; see [patches/niri/LICENSE](patches/niri/LICENSE).
