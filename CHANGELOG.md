# Changelog

## 1.3 - 2027-01-02

### Changed
- Move and copy: the recent folder list is more compact, scrolls, and keeps 50 folders instead of 15. The size is a setting in Preferences.
- Preferences → Keyboard is redesigned: click a shortcut and press the new keys, with no accelerator syntax to type. It warns when the keys are already in use, names the window each command belongs to, shows readable key names, lists main window commands first, and can be searched by shortcut. It replaces the "Keystroke converter".
- The Move, Copy and folder dialogs open faster: on X11 they appear without the window animation.
- The Flatpak uses GTK's OpenGL renderer, which opens new windows sooner.
- Dragging the image with the left button drags the file to other apps when the whole image fits in the view. A zoomed-in image still pans, and the middle button always drags the file.
- New setting Preferences → Windows → **Save session on exit** (on by default): the last folder and image reopen at the next start. The session is also saved at logout or when the app is terminated.

### Fixed
- **Copy Image**: pasting a large image no longer fails in some apps, such as DesignCraft.
- Flatpak: Plugins menu entries for apps installed on the system, such as Image Viewer, are shown and open. The Flatpak now needs permission to run programs on the host.
- On X11, confirmation and warning boxes, such as "Move to Trash", open over their parent window instead of on another monitor.
- Renaming files in the list no longer crashes the app after an earlier rename.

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
