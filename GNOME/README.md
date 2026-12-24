# Snow for GNOME ❄️

A GNOME Shell extension with snow, trees, ornaments and an occasional Santa sleigh. It targets GNOME Shell 46–50 on Wayland and X11. Live GNOME testing is still needed.

## Install

Clone the repository if you have not already done so

```bash
git clone https://github.com/BigPotato55/Snow.git
cd Snow/GNOME
```

If you already have the repository, open a terminal in its `GNOME` folder.

Copy the extension files into your GNOME extensions directory

```bash
mkdir -p "$HOME/.local/share/gnome-shell/extensions/snow@bigpotato55"
cp -r metadata.json extension.js scene.js assets "$HOME/.local/share/gnome-shell/extensions/snow@bigpotato55/"
```

Log out and back in if GNOME does not list the extension. Then enable it

```bash
gnome-extensions enable snow@bigpotato55
```

To stop the effect, run `gnome-extensions disable snow@bigpotato55`.

The extension draws on the primary monitor and hides in the Activities overview. Do not run the KDE overlay at the same time unless you want both effects.

## Development

From this folder, run `node test-scene.js` to test the animation.

To regenerate the bundled PNG artwork from the KDE assets, run `python3 build_assets.py` with PySide6 installed.
