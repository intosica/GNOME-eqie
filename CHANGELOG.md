# Changelog

## 1.2 - 2026-12-30

### Fixed
- File and folder dialogs: a long path no longer cuts off the current folder in the path bar.

## 1.1 - 2026-12-30

### Changed
- Large folders: images appear right away in the list view and no longer wait until all rows are measured.
- Large folders load faster, as hidden files are looked up once for each folder.
- Large images: files are read in the background, and metadata is read without loading the whole file.
- The image cache grows for images too large for it, if memory allows, so that read ahead works for them.
- The Plugins menu opens quickly with many files selected, and plugins load faster on startup.
- Moving the focus into or out of a text box no longer sets all keyboard shortcuts again.

### Fixed
- Scrolling with the pointer beside an open menu, or over the parent of a submenu, scrolls the menu. It closed the menu and then changed the image.
- The **Open With** plugin did nothing. It now shows the application chooser directly instead of starting a second process.

## 1.0 - 2026-12-30

First GNOME-eqie release, based on Geeqie 3.6.

### Added
- **Move to** submenu with recent destinations and **Clear history**.
- Move and Copy dialogs have an editable destination path, the last 15 folders and a clear button.
- Toolbar button style: icons, text, or icons and text.
- "Preferences saved" toast.
- Flatpak manifest and bundle.
- `run.sh` launcher, which also registers the app and its icon for the current user and `tools/screenshots.py`.

### Changed
- libadwaita application, header bar, Preferences and About windows.
- Flat symbolic icons and a new app icon.
- File actions come first in context menus; clipboard items are grouped.
- The status bar progress bar shows only while busy.
- Adding a shortcut uses the system folder chooser and names it after the folder.
- Ctrl+M moves files (was Ctrl+Shift+M).
- Scrolling outside an open menu closes it, so the wheel works on the view again.
- Long file names in the title no longer push toolbar buttons out of view.
- Renamed to GNOME-eqie with separate settings; bundled plugins control `gnome-eqie`.
- Minimum GTK lowered to 4.14.

### Fixed
- Pane separators no longer cover folder icons.
- Crash when the pointer rested on the folder path box (inherited from Geeqie).
- Shortcuts such as Ctrl+Q and Ctrl+F work while a text box has focus.
- GTK critical warning when renaming a file in the list.
