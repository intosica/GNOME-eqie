#!/usr/bin/env python3
# SPDX-License-Identifier: GPL-2.0-or-later
"""Render the README screenshots from made-up data, so no personal files can appear.

Needs a built tree, xvfb-run, xdotool, scrot and ImageMagick.
Usage: tools/screenshots.py
"""
import os
import random
import shutil
import subprocess
import sys
import time
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
APP = REPO / "build/src/gnome-eqie"
OUT = REPO / "doc/screenshots"
DEMO = Path("/tmp/gnome-eqie-demo")  # fixed, so the path bar reads the same every run
PICTURES = DEMO / "Pictures"
PROJECTS = ["AIXG", "Intosica", "YGO-DiX"]
NAMES = ["alpine-dawn", "amber-ridge", "blue-hour", "coastline", "desert-sun", "evergreen",
         "first-snow", "golden-field", "harbor-dusk", "lavender-hills", "midnight-peak", "spring-valley"]


def landscape(seed):
    """A procedural hills-and-sun picture as SVG."""
    rng = random.Random(seed)
    hue = rng.randrange(360)
    hills = ""
    for layer in range(4):
        base = 500 + layer * 110
        points = " ".join(f"{x},{base + rng.randrange(-90, 90)}" for x in range(0, 1601, 200))
        hills += (f'<polygon points="0,1000 {points} 1600,1000" '
                  f'fill="hsl({(hue + 150) % 360},35%,{50 - layer * 11}%)"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1000">'
            f'<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="hsl({hue},55%,38%)"/>'
            f'<stop offset="1" stop-color="hsl({(hue + 50) % 360},80%,82%)"/></linearGradient></defs>'
            f'<rect width="1600" height="1000" fill="url(#s)"/>'
            f'<circle cx="{rng.randrange(250, 1350)}" cy="{rng.randrange(180, 420)}" r="90" fill="#fff6d5"/>'
            f'{hills}</svg>')


def make_demo():
    shutil.rmtree(DEMO, ignore_errors=True)
    for name in PROJECTS:
        (PICTURES / name).mkdir(parents=True)
    for seed, name in enumerate(NAMES):
        svg = DEMO / f"{name}.svg"
        svg.write_text(landscape(seed))
        jpg = PICTURES / f"{name}.jpg"
        subprocess.run(["convert", svg, "-quality", "90", jpg], check=True)
        os.utime(jpg, (1767225600 + seed * 86400,) * 2)
        svg.unlink()

    config = DEMO / ".config"
    (config / "gtk-4.0").mkdir(parents=True)
    # Xvfb has no compositor, so popover shadows would be captured as black boxes
    (config / "gtk-4.0/gtk.css").write_text("popover, popover > contents, popover > arrow { box-shadow: none; }\n")
    (config / "gnome-eqie").mkdir()
    shortcuts = "".join(f'"{name}[path]{PICTURES / name}"\n' for name in PROJECTS)
    recent = "".join(f'"{PICTURES / name}"\n' for name in reversed(PROJECTS))  # oldest first
    (config / "gnome-eqie/history").write_text(
        f'#History lists\n\n[shortcuts]\n"Home[path]{DEMO}"\n{shortcuts}\n[move_copy]\n{recent}\n')


def xdo(*args):
    subprocess.run(["xdotool", *map(str, args)], check=True)
    time.sleep(1)


def capture():
    """Runs inside xvfb-run: one app launch per screenshot."""
    shots = {
        "main": ("", []),
        "move-to": ("", [("mousemove", 200, 447), ("click", 3), ("mousemove", 160, 528)]),
        "move-dialog": ("", [("mousemove", 200, 447), ("click", 1), ("key", "ctrl+m"), ("sleep", 2),
                                  ("mousemove", 975, 583), ("mousedown", 1), ("mouseup", 1)]),
        "dark": ("prefer-dark", [("mousemove", 28, 28), ("click", 1), ("mousemove", 800, 300)]),
    }
    for name, (scheme, actions) in shots.items():
        make_demo()
        env = dict(os.environ, ADW_DEBUG_COLOR_SCHEME=scheme)
        app = subprocess.Popen([APP, PICTURES], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        try:
            time.sleep(6)
            window = subprocess.check_output(["xdotool", "search", "--name", "GNOME-eqie"]).split()[-1]
            xdo("windowsize", window.decode(), 1280, 800, "windowmove", window.decode(), 0, 0)
            for action in actions:
                xdo(*action)
            time.sleep(3)
            subprocess.run(["scrot", "-o", OUT / f"{name}.png"], check=True)
            if name == "move-dialog":
                # The file chooser sidebar lists this computer's drives and bookmarks: blank them
                # out, keep only the dialog and its history popover (no compositor: black corners)
                subprocess.run(["mogrify", "-fill", "srgb(235,235,235)", "-draw", "rectangle 12,165 140,518",
                                "-fill", "srgb(250,250,250)", "-opaque", "black",
                                "-crop", "1150x652+0+0", "+repage", OUT / f"{name}.png"], check=True)
        finally:
            app.kill()
            app.wait()
    shutil.rmtree(DEMO)


def main():
    if "--inside-xvfb" in sys.argv:
        capture()
        return
    if not APP.exists():
        sys.exit("Build first: ninja -C build")
    OUT.mkdir(parents=True, exist_ok=True)
    env = {k: v for k, v in os.environ.items() if k != "WAYLAND_DISPLAY"}
    env.update(HOME=str(DEMO), XDG_CONFIG_HOME=str(DEMO / ".config"), XDG_DATA_HOME=str(DEMO / ".local/share"),
               XDG_CACHE_HOME=str(DEMO / ".cache"), GDK_BACKEND="x11", GSK_RENDERER="cairo", LANG="C.UTF-8",
               ADW_DISABLE_PORTAL="1", GDK_DEBUG="no-portals", NO_AT_BRIDGE="1", GIO_USE_VFS="local",
               GSETTINGS_BACKEND="memory", DBUS_SESSION_BUS_ADDRESS="unix:path=/nonexistent")
    subprocess.run(["xvfb-run", "-a", "-s", "-screen 0 1280x800x24",
                    sys.executable, __file__, "--inside-xvfb"], env=env, check=True)


if __name__ == "__main__":
    main()
