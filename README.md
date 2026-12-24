# Snow ❄️

Festive desktop snow for Linux, with snowy trees, falling ornaments and an occasional Santa sleigh. Choose the download for your desktop below.

| Desktop | Download | Installation |
| --- | --- | --- |
| KDE Plasma | [Snow-KDE.zip](https://github.com/BigPotato55/Snow/raw/refs/heads/main/downloads/Snow-KDE.zip) | [KDE instructions](#kde-plasma) |
| GNOME | [Snow-GNOME.zip](https://github.com/BigPotato55/Snow/raw/refs/heads/main/downloads/Snow-GNOME.zip) | [GNOME instructions](#gnome) |

## KDE Plasma

The KDE edition is a Python and Qt 6 overlay. It has been tried on KDE Plasma 6.5 (Wayland).

1. Download **Snow-KDE.zip** using the link above.
2. Extract the archive and open a terminal in the `Snow-KDE` folder.
3. Install the dependencies and start Snow.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python snow.py
```

Stop Snow with **Ctrl+C** in the terminal. If the overlay appears behind windows, check the window rules in Plasma.

For fewer flakes or a lower frame rate, run

```bash
python snow.py --flakes 60 --fps 30
```

Run `python snow.py --help` for all options.

## GNOME

The GNOME edition is a Shell extension targeting GNOME 46–50. It is designed for Wayland and X11. Live testing on GNOME is still needed.

1. Download **Snow-GNOME.zip** using the link above. Keep the ZIP archive intact.
2. Install it from a terminal. The command below assumes the file is in `~/Downloads`.

```bash
gnome-extensions install "$HOME/Downloads/Snow-GNOME.zip"
```

3. Log out and back in if the extension is not listed, then enable it.

```bash
gnome-extensions enable snow@bigpotato55
```

To stop the effect, run `gnome-extensions disable snow@bigpotato55`. The extension draws on the primary monitor and hides in the Activities overview. Do not run the KDE overlay at the same time unless you want both effects.

## Development

The Qt source lives in `snow.py` and `snow_model.py`. The GNOME extension lives in `gnome/`. Both editions share the artwork.

Run the animation tests from the repository root

```bash
python3 -m unittest discover -s tests -v
node gnome/test-scene.js
```

To rebuild both downloadable archives after changing the source, run `python3 tools/package_downloads.py`. If you change the artwork, first regenerate the GNOME sprites with `python3 gnome/build_assets.py` using PySide6.

[Original demo on X](https://x.com/ShilohAJohn/status/2001232432734069119)

See [LICENSE](LICENSE) for licensing.
