# 03 — Security & Least-Privilege Architecture

## 1. Honest Security Boundary Statement
In this 2D **Niri** workstation phase, **Trust Domain borders are visual organization cues** enforced by the Wayland compositor (`border` rules in `config.kdl`), **not** kernel-level sandbox boundaries. Enforced kernel isolation (namespaces, seccomp, cgroups v2, clipboard vault) belongs to SpheradianOS Milestone **M5**.

## 2. Least-Privilege Principles Applied Here
1. **Unprivileged User Session:** `niri`, `waybar`, `fuzzel`, `mako`, and `swaybg` run strictly under the unprivileged `spheradian` user; zero SUID helpers or root desktop daemons are introduced.
2. **Wayland Client Isolation:** Native Wayland clients cannot sniff keystrokes or inject synthetic input into other Wayland windows, and cannot draw over compositor-owned borders.
3. **No Telemetry / Local-Only:** Zero network telemetry sockets; launcher/search history is not exported off-device.
4. **Isolated VM Lab:** Testing runs inside a KVM-isolated guest (`~/VMs/spheradian-test/`) with user-mode NAT networking (`hostfwd=tcp:127.0.0.1:2222-:22`), a key and password created per VM, and `sudo` that asks for the password, rather than modifying the host OS.
5. **CI/CD Supply-Chain Hardening:**
   - GitHub Actions workflows default to `permissions: {}` and grant minimal `contents: read` per job.
   - All third-party Actions are pinned to full 40-character commit SHAs.
   - `persist-credentials: false` on `actions/checkout`.
   - Static security gates: `ruff` (`S` Bandit rules), `shellcheck`, `gitleaks`, `actionlint`, and `zizmor`.
