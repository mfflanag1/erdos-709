#!/bin/sh
set -eu
if [ "$#" -gt 1 ]; then
    echo "Usage: sh replay.sh [existing-mathlib-project]" >&2
    exit 2
fi
root=$(CDPATH= cd -- "$(dirname "$0")" && pwd)
if [ "$#" -eq 1 ]; then
    project=$(CDPATH= cd -- "$1" && pwd)
fi
cd "$root"
shasum -a 256 -c SHA256SUMS
scratch=$(mktemp -d)
trap 'rm -f "$scratch/exact.txt" "$scratch/axioms.txt"; rmdir "$scratch"' EXIT
python3 -B exact_checks.py > "$scratch/exact.txt"
diff -u exact_checks.txt "$scratch/exact.txt"
cat "$scratch/exact.txt"
if [ "$#" -eq 0 ]; then
    echo "Finite checks only. No Lean project supplied."
    exit 0
fi
cd "$project"
test "$(cat lean-toolchain)" = leanprover/lean4:v4.30.0
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c5ea00351c28e24afc9f0f84379aa41082b1188f
lake env lean -DwarningAsError=true "$root/Core709.lean" > "$scratch/axioms.txt"
diff -u "$root/axioms.txt" "$scratch/axioms.txt"
cat "$scratch/axioms.txt"
echo "Four supporting Lean lemmas passed. The full theorem is not formalized."
