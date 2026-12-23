#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
python verify_scope.py
for d in 4421000 4331000 4322000 3332000; do
 printf '\n%s\n' "$d"
 (cd "$d"; sh replay.sh "$@")
done
