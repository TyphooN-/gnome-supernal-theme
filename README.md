# Supernal for GNOME

[![Listed on Omarchy Theme Marketplace](https://themes.omarchy.org/badge-logo.svg)](https://themes.omarchy.org/themes/supernal)

Supernal brings the forest greens, ember reds and warm ivory of [@supernalmystic](https://x.com/supernalmystic)'s artwork to GNOME. It includes **20 original wallpapers**, one set made with [@eternalucis](https://x.com/eternalucis).

The same [palette](colors.toml) works with every wallpaper.

## Installation

You need GNOME 45 or newer and Python 3.11+. Run these commands as your normal user:

```sh
git clone https://github.com/TyphooN-/gnome-supernal-theme.git
cd gnome-supernal-theme
python3 install.py
```

The installer copies files to `~/.local/share`. It won't change your desktop settings.

## Apply the theme

1. **GTK and Shell:** Open GNOME Tweaks → **Appearance** and select **Supernal** under *Applications* and *Shell*.
2. **Wallpaper:** Open Settings → **Background** and pick any of the 20 images from `~/.local/share/wallpapers/Supernal/`.

## Terminal shortcuts

Apply the GTK theme:

```sh
gsettings set org.gnome.desktop.interface gtk-theme 'Supernal'
```

Set the wallpaper on all monitors:

```sh
gsettings set org.gnome.desktop.background picture-uri "file://${HOME}/.local/share/wallpapers/Supernal/HV01fe3WMAAb6XX.jpg"
```

## Update or remove

**Update:** In the cloned folder, run `git pull --ff-only`, then `python3 install.py`.

**Remove:** Run `python3 install.py --uninstall` from the project folder. This removes the installed files but doesn't restore your previous theme.

## What the theme changes

| Component | Behaviour |
| --- | --- |
| GTK apps | Forest-green windows and panels, black views, ivory text, ember accent buttons. |
| GNOME Shell | Dark header bars and sidebars matching the palette. |
| GDM login | Ember accent colour scheme on the login screen. |

The theme uses a single dark palette in `colors.toml`. It doesn't need custom fonts or icon themes.

## Wallpapers and artist credits

**Artwork:** [@supernalmystic](https://x.com/supernalmystic), with [@eternalucis](https://x.com/eternalucis) on *Surreal Cyborg Virtual Dimensions*.
**Theme and palette:** [TyphooN- (@MarketW1zardry)](https://x.com/MarketW1zardry).

The [20 JPEGs](backgrounds/) retain their source filenames. Sixteen are 2944 × 1648 and four are 3376 × 1440. The links below open the original posts on X and the individual images in this repository, in post order.

| Source post | Wallpapers |
| --- | --- |
| [Heavy Metal Mecha Babes](https://x.com/supernalmystic/status/2125355583541047391) · ultrawide | [1](backgrounds/HX7HW5-XkAEEvSb.jpg) · [2](backgrounds/HX7HXSwWAAEDFQj.jpg) · [3](backgrounds/HX7HX4IXMAAT3Ac.jpg) · [4](backgrounds/HX7HYbXXAAAaJCd.jpg) |
| [Mecha Musume](https://x.com/supernalmystic/status/2120998040312135964) | [1](backgrounds/HW9MVnVXYAEek3i.jpg) · [2](backgrounds/HW9MWNiXsAA1xNi.jpg) |
| [Surreal Cyborg Virtual Dimensions](https://x.com/supernalmystic/status/2117272712410198362) · with @eternalucis | [1](backgrounds/HWIPz94WkAE_I9k.jpg) · [2](backgrounds/HWIP6pMWIAEu-p7.jpg) · [3](backgrounds/HWIQORIXoAEYvya.jpg) · [4](backgrounds/HWIQQAXXgAAmRf3.jpg) |
| [Acid Mecha Knights](https://x.com/supernalmystic/status/2116335721170554992) | [1](backgrounds/HV66ckTWIAASzON.jpg) · [2](backgrounds/HV66g0BXQAALFyG.jpg) · [3](backgrounds/HV66xhnWYAAmC-Y.jpg) · [4](backgrounds/HV68EhvWgAApYIQ.jpg) |
| [Local AI is the future](https://x.com/supernalmystic/status/2115906238118555695) | [Tree](backgrounds/HV01fe3WMAAb6XX.jpg) |
| [Bio Acid Mecha](https://x.com/supernalmystic/status/2115549467394912416) | [1](backgrounds/HVvwaekW4AEoQdL.jpg) · [2](backgrounds/HVvwyN5XAAEH5xr.jpg) · [3](backgrounds/HVvwzwgXIAAd8_E.jpg) · [4](backgrounds/HVvw0XqWIAAaGVr.jpg) |
| [Shout out to @neet5tar](https://x.com/supernalmystic/status/2112532046216134680) | [Portrait](backgrounds/HVE4oTOX0AAtg9d.jpg) |

## Verification

The generated GTK and GDM files were checked against the original palette. Installation, removal and wallpaper discovery passed in an isolated session.

To check the generated files and run the tests:

```sh
python3 -B tools/build.py --check
python3 -B -m unittest discover -s tests -v
```

After editing `colors.toml`, run `python3 tools/build.py` to regenerate the GNOME files.

## License

The theme configuration, installer and tools are licensed under [GPL-3.0-or-later](LICENSE). The wallpapers are included with permission from the credited artists. The software licence does not extend to their artwork. Contact the artists about other uses.
