#!/usr/bin/env bash
# Create this VM's own SSH key and password, then render its cloud-init user-data.
# Usage: render-user-data.sh VM_DIR
set -euo pipefail

if [[ $# -ne 1 ]]; then
  echo "Usage: $0 VM_DIR" >&2
  exit 2
fi

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VM_DIR="$1"
KEY_FILE="${VM_DIR}/id_ed25519"
PASSWORD_FILE="${VM_DIR}/password"

umask 077
mkdir -p "${VM_DIR}/cloud-init"

if [[ ! -f "${KEY_FILE}" ]]; then
  ssh-keygen -q -t ed25519 -N "" -C "spheradian-test-vm" -f "${KEY_FILE}"
fi
if [[ ! -f "${PASSWORD_FILE}" ]]; then
  openssl rand -hex 12 > "${PASSWORD_FILE}"
fi

public_key="$(cat "${KEY_FILE}.pub")"
password_hash="$(openssl passwd -6 -stdin < "${PASSWORD_FILE}")"

user_data="$(cat "${ROOT_DIR}/vm/cloud-init/user-data")"
user_data="${user_data//@@SSH_PUBLIC_KEY@@/"${public_key}"}"
user_data="${user_data//@@PASSWORD_HASH@@/"${password_hash}"}"
printf '%s\n' "${user_data}" > "${VM_DIR}/cloud-init/user-data"
