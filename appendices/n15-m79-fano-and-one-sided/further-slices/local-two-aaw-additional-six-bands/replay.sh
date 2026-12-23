#!/bin/sh
set -eu
sha256sum -c SHA256SUMS
for d in h7k0 h7k1 h8k1 h10k6 h10k7 h11k8; do
 printf '\n%s\n' "$d"
 (cd "$d"; sh replay.sh "$@")
done
