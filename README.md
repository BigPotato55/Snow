# Snow ❄️

A festive desktop snow overlay for Linux, built with Python and Qt 6. Snowflakes drift across the screen while trees and ornaments add a little seasonal decoration.

## GNOME Shell version

The `gnome/` directory contains a separate GNOME Shell extension for Wayland and X11. It draws on the primary monitor, with snow, trees, ornaments and occasional Santa flybys. It hides in the Activities overview.

The extension targets GNOME Shell 46–50. The animation model and package have been checked locally, but live GNOME Shell testing is still needed.

From the repository directory, build and install the extension with

```bash
python3 gnome/package.py
gnome-extensions install gnome/snow@bigpotato55.zip
```

Log out and back in if GNOME does not list the newly installed extension, then enable it with

```bash
gnome-extensions enable snow@bigpotato55
```

Use `gnome-extensions disable snow@bigpotato55` to stop it. Do not run the Qt overlay at the same time unless you want both effects.

The bundled PNG assets are ready to use. To regenerate them after editing the artwork, run `python3 gnome/build_assets.py` with PySide6 installed. The standalone animation test runs with `node gnome/test-scene.js`.

The trees use a transparent vector illustration with snowy branches, warm lights, and colorful ornaments. The original bitmap remains available as a fallback. To regenerate the illustration, run `python3 tools/generate_tree.py`.

## Install

From the repository directory, create a virtual environment and install the dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Run

```bash
python snow.py
```

Stop the overlay with **Ctrl+C** in the terminal where it was launched.

### Options

| Option | Description |
| --- | --- |
| `--flakes 250` | Set the number of flakes from 0 to 2000. Default 100. |
| `--fps 30` | Set the target frame rate from 15 to 120. Default 60. |
| `--no-decorations` | Hide trees and ornaments. |
| `--seed 42` | Repeat the initial arrangement. |
| `--help` | Show all options. |

For a lighter effect, try `python snow.py --flakes 60 --fps 30`.

## Desktop compatibility

The overlay targets the primary screen and requests a transparent, click-through, always-on-top window. The desktop compositor ultimately decides how to handle these window hints.

The project has been tried on KDE Plasma 6.5 (Wayland) and COSMIC. If the overlay does not cover the desired windows, use your desktop's window rules to adjust fullscreen or stacking behavior. On COSMIC, the Sticky Windows setting may also help.

[Original demo on X](https://x.com/ShilohAJohn/status/2001232432734069119)

## Tests

Run the animation tests from the repository directory. They do not require a graphical desktop.

```bash
python -m unittest discover -s tests -v
```

See [LICENSE](LICENSE) for licensing.
