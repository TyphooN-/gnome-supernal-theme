"""Exercise the installer in a temporary home, never the current desktop."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class Install(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.data = self.home / '.local/share'
        self.env = {'HOME': str(self.home), 'XDG_DATA_HOME': str(self.data)}

    def invoke(self, *args, success=True):
        result = subprocess.run([sys.executable, '-B', ROOT / 'install.py', *args],
                                env=self.env, cwd=self.home, text=True, capture_output=True)
        self.assertEqual(result.returncode == 0, success, result.stdout + result.stderr)
        return result.stderr

    def test_round_trip(self):
        self.invoke()
        paths = [Path('gnome-shell/gnome-supernal.css'), Path('gdm/GdmSettings.d/gnome-supernal.conf')]
        for path in paths:
            full = self.data / 'themes/Supernal' / path
            self.assertTrue(full.is_file(), f'Not installed: {path}')
            self.assertEqual(full.read_bytes(), (ROOT / path).read_bytes())
        wallpapers = self.data / 'wallpapers/Supernal'
        self.assertEqual(len(list(wallpapers.iterdir())), 20)
        for image in (ROOT / 'backgrounds').iterdir():
            self.assertEqual((wallpapers / image.name).read_bytes(), image.read_bytes())
        self.invoke('--uninstall')
        remaining = [p for p in self.home.rglob('*') if p.is_file()]
        self.assertEqual(len(remaining), 0)


if __name__ == '__main__':
    unittest.main()
