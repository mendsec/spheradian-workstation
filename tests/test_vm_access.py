"""Tests for the access rules of the QEMU test VM."""

import re
import shutil
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VM = ROOT / "vm"
RENDER = VM / "render-user-data.sh"


def render(vm_dir: Path) -> str:
    subprocess.run([str(RENDER), str(vm_dir)], check=True, capture_output=True)  # noqa: S603
    return (vm_dir / "cloud-init" / "user-data").read_text(encoding="utf-8")


class TestVmAccess(unittest.TestCase):
    def test_every_forwarded_port_listens_on_loopback_only(self) -> None:
        script = (VM / "run-vm.sh").read_text(encoding="utf-8")
        forwards = re.findall(r"hostfwd=(\S+?)[\"',\s]", script)
        self.assertTrue(forwards)
        for forward in forwards:
            self.assertRegex(forward, r"^tcp:127\.0\.0\.1:")

    def test_template_has_no_shared_password_or_unrestricted_sudo(self) -> None:
        template = (VM / "cloud-init" / "user-data").read_text(encoding="utf-8")
        self.assertNotIn("plain_text_passwd", template)
        self.assertNotIn("NOPASSWD", template)
        self.assertIn("ssh_pwauth: false", template)

    def test_vm_user_is_not_in_the_input_or_admin_groups(self) -> None:
        template = (VM / "cloud-init" / "user-data").read_text(encoding="utf-8")
        match = re.search(r"^\s+groups: (.+)$", template, re.MULTILINE)
        self.assertIsNotNone(match)
        groups = {group.strip() for group in match.group(1).split(",")}
        self.assertTrue(groups.isdisjoint({"input", "admin", "sudo"}))


@unittest.skipUnless(
    shutil.which("ssh-keygen") and shutil.which("openssl"), "needs ssh-keygen and openssl"
)
class TestRenderUserData(unittest.TestCase):
    def test_each_vm_gets_its_own_key_and_password(self) -> None:
        with tempfile.TemporaryDirectory() as first, tempfile.TemporaryDirectory() as second:
            one, two = render(Path(first)), render(Path(second))
            public_key = (Path(first) / "id_ed25519.pub").read_text(encoding="utf-8").strip()
            password = (Path(first) / "password").read_text(encoding="utf-8").strip()
        self.assertNotIn("@@", one)
        self.assertIn(public_key, one)
        self.assertRegex(one, r'hashed_passwd: "\$6\$')
        self.assertNotIn(password, one)
        self.assertNotEqual(one, two)

    def test_credentials_are_private_and_kept_between_runs(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            vm_dir = Path(tmp)
            render(vm_dir)
            names = ("id_ed25519", "password", "cloud-init/user-data")
            for name in names:
                self.assertEqual(stat.S_IMODE((vm_dir / name).stat().st_mode), 0o600, name)
            before = [(vm_dir / name).read_text(encoding="utf-8") for name in names[:2]]
            render(vm_dir)
            after = [(vm_dir / name).read_text(encoding="utf-8") for name in names[:2]]
        self.assertEqual(before, after)
