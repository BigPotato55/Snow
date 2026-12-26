# Snow for KDE Plasma ❄️

A transparent desktop overlay built with Python and Qt 6. The project has been tried on KDE Plasma 6.5 (Wayland).

## Install and run

Clone the repository if you have not already done so

```bash
git clone https://github.com/BigPotato55/Snow.git
cd Snow/KDE
```

If you already have the repository, open a terminal in its `KDE` folder.

Create a virtual environment and install the dependencies

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python snow.py
```

Stop the overlay with **Ctrl+C**. Plasma window rules may affect whether it stays above other windows.

On Plasma, Snow creates a KWin rule to keep its overlay above other windows on first launch. This adds a rule named **Snow Overlay — keep above** in System Settings → Window Management → Window Rules. You can edit or remove it there. Use `python snow.py --no-kwin-rule` to skip creating the rule. The rule requires `kreadconfig6`, `kwriteconfig6` and `gdbus`.

## Options

```bash
python snow.py --flakes 60 --fps 30
python snow.py --help
```

Use `--no-decorations` to hide trees, ornaments and Santa.

## Tests

From this folder, run `python3 -m unittest discover -s tests -v`.
