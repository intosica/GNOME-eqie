<p align="center"><img src="data/icons/svg/org.geeqie.Geeqie.svg" width="128" alt=""></p>

# GNOME-eqie

A fork of the [Geeqie](https://github.com/BestImageViewer/geeqie) image viewer and organizer, restyled for the GNOME desktop with GTK 4 and libadwaita.

![Main window](doc/screenshots/main.png)

| Move to a recent folder | Move dialog with folder history |
|---|---|
| ![Move to menu](doc/screenshots/move-to.png) | ![Move dialog](doc/screenshots/move-dialog.png) |

![Dark style with thumbnails](doc/screenshots/dark.png)

*Screenshots use generated pictures and folders.*

## What differs from Geeqie

- Header bar toolbar with symbolic icons, shown as icons, text or both.
- Follows the system light or dark style.
- **Move to** menu that remembers recent destinations.
- Move and Copy dialogs with an editable destination, the last 15 folders and a clear button, as in XnView MP.
- Ctrl+M moves files; shortcuts keep working while a text box has focus.
- Shorter context menus and a quieter status bar.
- GNOME-style Preferences and About windows.
- Installs beside Geeqie, with its own settings.

## Install

Download `GNOME-eqie.flatpak` from the [latest release](https://github.com/intosica/GNOME-eqie/releases/latest), then:

```sh
flatpak install --user GNOME-eqie.flatpak
flatpak run io.github.intosica.GnomeEqie
```

The bundle uses the GNOME 50 runtime from Flathub, which `flatpak install` fetches if needed.

## Build and run

Needs GTK 4.14 or newer, libadwaita 1.5 or newer, Meson and Ninja. [INSTALL.md](INSTALL.md) lists the optional image libraries.

```sh
git clone https://github.com/intosica/GNOME-eqie
cd GNOME-eqie
./run.sh ~/Pictures
```

To install: `meson setup build && sudo ninja -C build install`.

To build and install the Flatpak yourself:

```sh
flatpak-builder --user --install --force-clean build-flatpak io.github.intosica.GnomeEqie.yml
```

Some optional formats and features, such as PDF, RAW and HEIF extras, depend on libraries the GNOME runtime may not include.

## Development

- Tests: `meson test -C build`
- README screenshots: `tools/screenshots.py` (needs `xvfb-run`, `xdotool`, `scrot` and ImageMagick)
- Changes: [CHANGELOG.md](CHANGELOG.md). Geeqie's own history is in [NEWS](NEWS).

## Credits and license

GNOME-eqie is built on Geeqie, by the [Geeqie contributors](data/authors), which began as John Ellis's GQview. Licensed under [GPL-2.0-or-later](COPYING).
