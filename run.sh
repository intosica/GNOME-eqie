#!/bin/sh
# SPDX-License-Identifier: GPL-2.0-or-later
# Build and launch GNOME-eqie from this checkout. Usage: ./run.sh [file or folder]
dir=$(dirname "$(realpath "$0")")
[ -f "$dir/build/build.ninja" ] || meson setup "$dir/build" "$dir" || exit 1
ninja -C "$dir/build" || exit 1

# The dock takes the app icon from an installed desktop entry, so register
# this checkout for the current user.
data=${XDG_DATA_HOME:-$HOME/.local/share}
mkdir -p "$data/applications" "$data/icons/hicolor/scalable/apps"
cp "$dir/data/icons/svg/org.geeqie.Geeqie.svg" "$data/icons/hicolor/scalable/apps/io.github.intosica.GnomeEqie.svg"
sed "s|^Exec=gnome-eqie|Exec=\"$dir/run.sh\"|" "$dir/build/io.github.intosica.GnomeEqie.desktop" > "$data/applications/io.github.intosica.GnomeEqie.desktop"
# GNOME Shell rescans the icon theme only when its top folder changes.
touch "$data/icons/hicolor"

PATH="$dir/build/src:$PATH" exec "$dir/build/src/gnome-eqie" "$@"
