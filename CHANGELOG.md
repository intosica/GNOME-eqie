# Changelog

## Unreleased

First GNOME-eqie changes, on top of Geeqie 3.6.

### Added
- **Move to** submenu with recent destinations and **Clear history**.
- Move and Copy dialogs have an editable destination path, the last 15 folders and a clear button.
- Toolbar button style: icons, text, or icons and text.
- "Preferences saved" toast.
- `run.sh` launcher, which also registers the app and its icon for the current user and `tools/screenshots.py`.

### Changed
- libadwaita application, header bar, Preferences and About windows.
- Flat symbolic icons and a new app icon.
- File actions come first in context menus; clipboard items are grouped.
- The status bar progress bar shows only while busy.
- Adding a shortcut uses the system folder chooser and names it after the folder.
- Renamed to GNOME-eqie with separate settings; bundled plugins control `gnome-eqie`.
- Minimum GTK lowered to 4.14.

### Fixed
- Pane separators no longer cover folder icons.
- Crash when the pointer rested on the folder path box (inherited from Geeqie).
- Shortcuts such as Ctrl+Q and Ctrl+F work while a text box has focus.
