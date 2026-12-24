# Snow for KDE Plasma ❄️

A transparent desktop overlay built with Python and Qt 6. The project has been tried on KDE Plasma 6.5 (Wayland).

## Download

Download [Snow-KDE.zip](https://github.com/BigPotato55/Snow/raw/refs/heads/main/KDE/Snow-KDE.zip) and extract it.

## Install and run

Open a terminal in the extracted `Snow-KDE` folder, then run

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python snow.py
```

Stop the overlay with **Ctrl+C**. Plasma window rules may affect whether it stays above other windows.

## Options

```bash
python snow.py --flakes 60 --fps 30
python snow.py --help
```

Use `--no-decorations` to hide trees, ornaments and Santa.

## Development

From this folder, run `python3 -m unittest discover -s tests -v` to test the animation. Rebuild the download with `python3 tools/package.py`.
