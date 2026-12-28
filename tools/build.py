"""Generate the GNOME GTK colour scheme and GDM login colours from Supernal's palette."""

import argparse
from pathlib import Path
import tomllib

ROOT = Path(__file__).resolve().parents[1]


def rgb(value):
    return value.removeprefix('#').lower()


def gtk(c):
    # Map the source palette to GTK named colours and widget CSS.
    lines = [
        '@define-color accent_color #' + rgb(c['accent']) + ';',
        '@define-color accent_bg_color #' + rgb(c['accent']) + ';',
        '@define-color accent_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color window_bg_color #' + rgb(c['dark_background']) + ';',
        '@define-color window_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color view_bg_color #' + rgb(c['background']) + ';',
        '@define-color view_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color headerbar_bg_color #' + rgb(c['darker_background']) + ';',
        '@define-color headerbar_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color sidebar_bg_color #' + rgb(c['dark_background']) + ';',
        '@define-color sidebar_fg_color #' + rgb(c['light_foreground']) + ';',
        '@define-color secondary_sidebar_bg_color #' + rgb(c['darker_background']) + ';',
        '@define-color secondary_sidebar_fg_color #' + rgb(c['light_foreground']) + ';',
        '@define-color card_bg_color #' + rgb(c['dark_background']) + ';',
        '@define-color card_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color popovers_bg_color #' + rgb(c['darker_background']) + ';',
        '@define-color popover_fg_color #' + rgb(c['light_foreground']) + ';',
        '@define-color dialog_bg_color #' + rgb(c['dark_background']) + ';',
        '@define-color dialog_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color overview_bg_color #' + rgb(c['darker_background']) + ';',
        '@define-color overview_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color text_view_bg_color #' + rgb(c['background']) + ';',
        '@define-color text_view_fg_color #' + rgb(c['foreground']) + ';',
        '@define-color error_bg_color #' + rgb(c['red']) + ';',
        '@define-color error_fg_color #' + rgb(c['bright_foreground']) + ';',
        '@define-color success_bg_color #' + rgb(c['green']) + ';',
        '@define-color success_fg_color #' + rgb(c['dark_background']) + ';',
        '@define-color warning_bg_color #' + rgb(c['yellow']) + ';',
        '@define-color warning_fg_color #' + rgb(c['darker_background']) + ';',
        '',
        '/* Widget colours */',
        '.accent { background: #' + rgb(c['accent']) + '; color: #' + rgb(c['foreground']) + '; }',
        '.selection { background: #' + rgb(c['selection']) + '; color: #' + rgb(c['bright_foreground']) + '; }',
        'textview text, .view { background: #' + rgb(c['background']) + '; color: #' + rgb(c['foreground']) + '; }',
        'headerbar { background: #' + rgb(c['darker_background']) + '; color: #' + rgb(c['foreground']) + '; }',
        'sidebar { background: #' + rgb(c['dark_background']) + '; color: #' + rgb(c['light_foreground']) + '; }',
    ]
    return '\n'.join(lines)


def gdm(c):
    # GDM uses the same palette for the login screen.
    lines = [
        '[org.gnome.desktop.interface]',
        "color-scheme='#" + rgb(c['accent']) + "'",
        '',
        '[org.gnome.desktop.wm.preferences]',
        "theme='#" + rgb(c['darker_background']) + "'",
    ]
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='fail on missing or stale files without writing')
    args = parser.parse_args()
    palette = tomllib.loads((ROOT / 'colors.toml').read_text())
    outputs = {
        'gnome-shell/gnome-supernal.css': gtk(palette),
        'gdm/GdmSettings.d/gnome-supernal.conf': gdm(palette),
    }
    for name, text in outputs.items():
        path = ROOT / name
        if args.check:
            if not path.is_file() or path.read_bytes() != text.encode():
                raise SystemExit(f'{name} is missing or stale; run python3 tools/build.py')
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text)
        print(name, 'OK' if args.check else 'written')


if __name__ == '__main__':
    main()
