"""Install a narrowly matched KWin rule for the Snow overlay on Plasma."""
import os
import shutil
import subprocess
import sys

RULE_ID = "c64b2590-437a-48e1-a26f-5477de1548df"


def ensure_kwin_rule(environment=None, run=subprocess.run, which=shutil.which):
    env = os.environ if environment is None else environment
    desktop = (env.get("XDG_CURRENT_DESKTOP", "") + ":" +
               env.get("XDG_SESSION_DESKTOP", "")).lower()
    if "kde" not in desktop and "plasma" not in desktop and not env.get("KDE_FULL_SESSION"):
        return False
    if not all(which(tool) for tool in ("kreadconfig6", "kwriteconfig6", "gdbus")):
        print("Snow: KWin rule tools are unavailable.", file=sys.stderr)
        return False

    def read(key):
        return run(["kreadconfig6", "--file", "kwinrulesrc", "--group", "General",
                    "--key", key], check=True, capture_output=True, text=True).stdout.strip()

    def write(group, key, value):
        run(["kwriteconfig6", "--file", "kwinrulesrc", "--group", group,
             "--key", key, str(value)], check=True, capture_output=True, text=True)

    try:
        rules = [item for item in read("rules").split(",") if item]
        if RULE_ID in rules:
            return False
        for key, value in {
            "Description": "Snow Overlay — keep above",
            "wmclass": "snow-desktop",
            "wmclassmatch": "1",
            "above": "true",
            "aboverule": "3",  # Apply initially, allowing the user to change it later.
        }.items():
            write(RULE_ID, key, value)
        rules.append(RULE_ID)
        write("General", "rules", ",".join(rules))
        write("General", "count", len(rules))
        run(["gdbus", "call", "--session", "--dest", "org.kde.KWin",
             "--object-path", "/KWin", "--method", "org.kde.KWin.reconfigure"],
            check=True, capture_output=True, text=True, timeout=5)
        return True
    except (OSError, subprocess.SubprocessError) as error:
        print(f"Snow: could not apply the KWin rule: {error}", file=sys.stderr)
        return False
