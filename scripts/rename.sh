#!/usr/bin/env bash
# Run from the repo root:  bash rename.sh
set -euo pipefail

[ -d "Programming and Computer Science" ] || [ -d "Programming_and_Computer_Science" ] \
  || [ -d "Programming_And_Computer_Science" ] \
  || { echo "Run this from the repo root."; exit 1; }

has() { find "$(dirname "$1")" -mindepth 1 -maxdepth 1 -name "$(basename "$1")" | grep -q .; }

move() {
  if [ -n "$(git ls-files -- "$1" 2>/dev/null)" ]; then git mv "$1" "$2"; else mv "$1" "$2"; fi
}

ren() {  # ren <parent> <old> <new>
  local src="$1/$2" dst="$1/$3"
  has "$src" || return 0
  if has "$dst"; then echo "SKIP (target exists): $dst"; return 0; fi
  move "$src" "$src.tmp_rename"   # two steps so case-only renames work on /mnt/c
  move "$src.tmp_rename" "$dst"
  echo "$src -> $dst"
}

P=Programming_And_Computer_Science
ren . "Programming and Computer Science" "$P"
ren . "Programming_and_Computer_Science" "$P"

S1="$P/S1_Computer_Setup_Command_Line_And_Git"
ren "$P" S1_Computer_Setup_Command_Line_and_Git S1_Computer_Setup_Command_Line_And_Git

A="$S1/S1.1_Terminal_And_File_System"
ren "$S1" "S1.1 Terminal and File System" S1.1_Terminal_And_File_System
ren "$A" S1_1_Terminal_and_File_System.pdf S1_1_Terminal_And_File_System.pdf

B="$S1/S1.2_Git_And_GitHub"
ren "$S1" "S1.2 Git and GitHub" S1.2_Git_And_GitHub
ren "$B" S1_2_Git_and_GitHub.pdf S1_2_Git_And_GitHub.pdf

C="$S1/S1.3_Python_Environments_And_Editors"
ren "$S1" "S1.3 Python environments and editors" S1.3_Python_Environments_And_Editors
ren "$C" S1_3_Python_environments_and_editors.pdf S1_3_Python_Environments_And_Editors.pdf

S2="$P/S2_Python_Fundamentals"
D="$S2/S2.1_Variables_Types_And_IO"
ren "$S2" "S2.1 Variables, types and IO" S2.1_Variables_Types_And_IO
ren "$D" S2_1_Variables_types_and_IO.pdf S2_1_Variables_Types_And_IO.pdf

echo "Done."
