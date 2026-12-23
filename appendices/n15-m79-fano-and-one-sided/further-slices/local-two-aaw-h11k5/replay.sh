#!/bin/sh
set -eu
cd "$(dirname "$0")"
case ${1-} in ''|--fresh) ;; *) exit 2;; esac
[ "$#" -le 1 ]
sha256sum -c SHA256SUMS
scratch=$(mktemp -d)
trap 'rm -rf "$scratch"' EXIT HUP INT TERM
python3 planning.py > "$scratch/plans.jsonl"
cmp plans.jsonl "$scratch/plans.jsonl"
python3 verify.py fixtures.jsonl witnesses.jsonl > "$scratch/replay.txt"
cmp replay.txt "$scratch/replay.txt"
cat replay.txt
if [ "${1-}" = --fresh ]; then
  python3 produce.py fixtures.jsonl > "$scratch/witnesses.jsonl"
  cmp witnesses.jsonl "$scratch/witnesses.jsonl"
  python3 verify.py fixtures.jsonl "$scratch/witnesses.jsonl"
fi
