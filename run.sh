#!/bin/sh
# SPDX-License-Identifier: GPL-2.0-or-later
# Build and launch GNOME-eqie from this checkout. Usage: ./run.sh [file or folder]
dir=$(dirname "$(realpath "$0")")
[ -f "$dir/build/build.ninja" ] || meson setup "$dir/build" "$dir" || exit 1
ninja -C "$dir/build" || exit 1
PATH="$dir/build/src:$PATH" exec "$dir/build/src/gnome-eqie" "$@"
