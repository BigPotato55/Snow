# Snow for GNOME ❄️

A GNOME Shell extension with snow, trees, ornaments and an occasional Santa sleigh. It targets GNOME Shell 46–50 on Wayland and X11. Live GNOME testing is still needed.

## Download

Download [Snow-GNOME.zip](https://github.com/BigPotato55/Snow/raw/refs/heads/main/GNOME/Snow-GNOME.zip). Keep the ZIP archive intact.

## Install

If the file is in `~/Downloads`, run

```bash
gnome-extensions install "$HOME/Downloads/Snow-GNOME.zip"
```

Log out and back in if the extension is not listed. Then enable it with

```bash
gnome-extensions enable snow@bigpotato55
```

To stop the effect, run `gnome-extensions disable snow@bigpotato55`.

The extension draws on the primary monitor and hides in the Activities overview. Do not run the KDE overlay at the same time unless you want both effects.

## Development

From this folder, run `node test-scene.js` to test the animation and `python3 package.py` to rebuild the ZIP.

To regenerate the bundled PNG artwork from the KDE assets, run `python3 build_assets.py` with PySide6 installed.
