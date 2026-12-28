#!/usr/bin/env python3
"""Install the Supernal GNOME theme and wallpapers to the user's home."""

from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
HOME = Path.home()
DATA = HOME / '.local/share'


def main():
    DATA.mkdir(parents=True, exist_ok=True)
    for src, dst in [
        ('gnome-shell/gnome-supernal.css', DATA / 'themes/Supernal/gnome-shell/gnome-supernal.css'),
        ('gdm/GdmSettings.d/gnome-supernal.conf', DATA / 'themes/Supernal/gdm/GdmSettings.d/gnome-supernal.conf'),
    ]:
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / src, dst)

    wallpapers = DATA / 'wallpapers/Supernal'
    wallpapers.mkdir(parents=True, exist_ok=True)
    for image in (ROOT / 'backgrounds').iterdir():
        shutil.copyfile(image, wallpapers / image.name)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--uninstall', action='store_true')
    args = parser.parse_args()
    if args.uninstall:
        for path in [DATA / 'themes/Supernal/gnome-shell/gnome-supernal.css',
                     DATA / 'themes/Supernal/gdm/GdmSettings.d/gnome-supernal.conf']:
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.is_file():
                path.unlink()
        wallpapers = DATA / 'wallpapers/Supernal'
        for image in wallpapers.iterdir() if wallpapers.exists() else []:
            image.unlink()
    else:
        main()
