#!/bin/sh
# Refetch the files under snapshot/rattle/ from the pinned commit.
# Usage: sh tools/fetch_snapshot.sh
set -e
HERE=$(cd "$(dirname "$0")/.." && pwd)
TMP=$(mktemp -d)
cd "$TMP"
git init -q
git remote add origin https://github.com/anthropics/rattle.git
git config core.sparseCheckout true
git sparse-checkout init --cone
git sparse-checkout set skills rattle/docs rattle/tests/first_programs \
    rattle/tests/programs rattle/tests/dialect rattle/tests/outside \
    rattle/examples rattle/library/core rattle/library/std \
    rattle/compiler/proving rattle/compiler/backend antt/docs
git fetch -q --depth 1 origin 3237c1496bb7566637d2bacf51c67d8c984d4e56
git checkout -q FETCH_HEAD
echo "Fetched the tree at 3237c1496bb7566637d2bacf51c67d8c984d4e56"
echo "Copy the files named in snapshot/PINNED.md into $HERE/snapshot/rattle"
rm -rf "$TMP"
