# Security Policy

## Scope & Honest Boundaries
- **2D Planisphere (Niri):** Trust Domain window borders are visual cues enforced by the Wayland compositor, **not** kernel-level sandbox boundaries.
- **VM Lab:** QEMU user-mode networking binds SSH forwarding exclusively to `127.0.0.1:2222`. SSH accepts only the key that `vm/setup-vm.sh` creates for each VM. The password, also created per VM, is used for `sudo` and screen unlock and stays in the VM directory with mode `0600`.

## Reporting a Vulnerability
Do not open public issues for security vulnerabilities. Report privately to the repository maintainer (`mendsec`).
