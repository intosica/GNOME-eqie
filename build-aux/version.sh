#!/bin/sh
# SPDX-License-Identifier: GPL-2.0-or-later

## @file
## @brief Print the GNOME-eqie version number
##
## This script is called from meson.build.
## The version is the first release heading in CHANGELOG.md, of the form:
## ## &lt;n.m[.p]&gt; - &lt;YYYY-MM-DD&gt;
##

sed -n 's/^## \([0-9][0-9.]*\).*/\1/p' "$(dirname "$0")/../CHANGELOG.md" | head -n 1
