"""Checks for the GNOME theme files, without a desktop session."""

from hashlib import sha256
from pathlib import Path
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
PALETTE = tomllib.loads((ROOT / 'colors.toml').read_text())


def rgb(role):
    return PALETTE[role][1:].lower()


class Theme(unittest.TestCase):
    def test_artwork_credits(self):
        self.assertTrue((ROOT / 'README.md').is_file(), 'Missing artist credits')
        text = (ROOT / 'README.md').read_text()
        posts = [line for line in text.splitlines() if 'https://x.com/supernalmystic/status/' in line]
        self.assertEqual(len(posts), 7)
        names = set()
        for post in posts:
            names.update(w for w in ['HX7HW5-XkAEEvSb.jpg', 'HX7HXSwWAAEDFQj.jpg', 'HX7HX4IXMAAT3Ac.jpg',
                                     'HX7HYbXXAAAaJCd.jpg', 'HW9MVnVXYAEek3i.jpg', 'HW9MWNiXsAA1xNi.jpg',
                                     'HWIPz94WkAE_I9k.jpg', 'HWIP6pMWIAEu-p7.jpg', 'HWIQORIXoAEYvya.jpg',
                                     'HWIQQAXXgAAmRf3.jpg', 'HV66ckTWIAASzON.jpg', 'HV66g0BXQAALFyG.jpg',
                                     'HV66xhnWYAAmC-Y.jpg', 'HV68EhvWgAApYIQ.jpg', 'HV01fe3WMAAb6XX.jpg',
                                     'HVvwaekW4AEoQdL.jpg', 'HVvwyN5XAAEH5xr.jpg', 'HVvwzwgXIAAd8_E.jpg',
                                     'HVvw0XqWIAAaGVr.jpg', 'HVE4oTOX0AAtg9d.jpg'] if w in post)
        self.assertEqual(len(names), 20, f'Missing {20-len(names)} wallpapers')

    def test_original_wallpapers(self):
        files = sorted((ROOT / 'backgrounds').iterdir())
        self.assertEqual(len(files), 20)
        inventory = sha256()
        for image in files:
            self.assertTrue(image.is_file() and not image.is_symlink())
            inventory.update(image.name.encode() + b'\0' + sha256(image.read_bytes()).digest())
        self.assertEqual(inventory.hexdigest(),
                         'd43973021a54d143fb8be9ce812414d9009fb4d5d659a08b11db02322825b51f')

    def test_gtk_theme(self):
        path = ROOT / 'gnome-shell/gnome-supernal.css'
        self.assertTrue(path.is_file(), 'Missing GTK theme')
        css = path.read_text()
        for role in ['accent', 'dark_background', 'background', 'foreground', 'selection']:
            self.assertIn('#' + rgb(role), css, f'Missing colour {role}')

    def test_gdm_settings(self):
        path = ROOT / 'gdm/GdmSettings.d/gnome-supernal.conf'
        self.assertTrue(path.is_file(), 'Missing GDM login settings')
        config = path.read_text()
        self.assertIn('[org.gnome.desktop.interface]', config)
        self.assertIn('#' + rgb('accent'), config)


if __name__ == '__main__':
    unittest.main()
