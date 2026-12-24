#!/usr/bin/env bash
set -euo pipefail
umask 077

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_DIR="${VM_DIR:-${HOME}/VMs/spheradian-test}"
BASE_IMG="${VM_DIR}/debian-13-base.qcow2"
DISK_IMG="${VM_DIR}/disk.qcow2"
SEED_ISO="${VM_DIR}/seed.iso"

mkdir -p "${VM_DIR}"

if [[ ! -f "${BASE_IMG}" ]]; then
  echo "Downloading Debian 13 (trixie) generic amd64 image..."
  curl -fL -o "${BASE_IMG}" "https://cloud.debian.org/images/cloud/trixie/latest/debian-13-generic-amd64.qcow2"
fi

if [[ -f "${DISK_IMG}" ]]; then
  echo "Note: ${DISK_IMG} exists and keeps the login it was first started with." >&2
  echo "To use this VM's own key and password, delete that disk and run this script again." >&2
else
  echo "Creating 20G QCOW2 overlay disk at ${DISK_IMG}..."
  qemu-img create -f qcow2 -b "${BASE_IMG}" -F qcow2 "${DISK_IMG}" 20G
fi

"${ROOT_DIR}/vm/render-user-data.sh" "${VM_DIR}"

echo "Building cloud-init seed ISO at ${SEED_ISO}..."
genisoimage -output "${SEED_ISO}" -volid cidata -joliet -rock \
  "${VM_DIR}/cloud-init/user-data" \
  "${ROOT_DIR}/vm/cloud-init/meta-data"

echo "VM ready in ${VM_DIR}! Start it with: ${ROOT_DIR}/vm/run-vm.sh"
