#!/usr/bin/env bash
set -euo pipefail

VM_DIR="${VM_DIR:-${HOME}/VMs/spheradian-test}"
DISK_IMG="${VM_DIR}/disk.qcow2"
SEED_ISO="${VM_DIR}/seed.iso"

if [[ ! -f "${DISK_IMG}" || ! -f "${SEED_ISO}" ]]; then
  echo "VM files missing in ${VM_DIR}. Run vm/setup-vm.sh first." >&2
  exit 1
fi

echo "Starting Spheradian-Workstation VM. SSH: ssh -i ${VM_DIR}/id_ed25519 -p 2222 spheradian@127.0.0.1"
echo "Password for sudo and screen unlock: ${VM_DIR}/password"
VGA_ARGS=(-device virtio-vga -display sdl)
if [[ "${1:-}" == "--gl" ]]; then
  VGA_ARGS=(-device virtio-vga-gl -display "sdl,gl=on")
fi

exec qemu-system-x86_64 \
  -name "Spheradian-Workstation" \
  -enable-kvm \
  -cpu host \
  -m 4096 \
  -smp 4 \
  -drive "file=${DISK_IMG},format=qcow2,if=virtio" \
  -drive "file=${SEED_ISO},format=raw,if=virtio,readonly=on" \
  "${VGA_ARGS[@]}" \
  -nic "user,model=virtio-net-pci,hostfwd=tcp:127.0.0.1:2222-:22" \
  -device qemu-xhci \
  -device usb-tablet
