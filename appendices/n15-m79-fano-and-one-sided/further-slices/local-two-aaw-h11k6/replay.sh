#!/bin/sh
set -eu
cd "$(dirname "$0")"
D=$(mktemp -d)
trap 'rm -rf "$D"' EXIT HUP INT TERM
case ${1-} in ''|--fresh) ;; *) exit 2;; esac
[ "$#" -le 1 ]
sha256sum -c SHA256SUMS
python3 planning.py > "$D/plans.jsonl"; cmp plans.jsonl "$D/plans.jsonl"
python3 model441.py > "$D/plans441W.jsonl"; cmp plans441W.jsonl "$D/plans441W.jsonl"
python3 verify441.py plans441W.jsonl
sh wide/replay.sh "${1-}"
python3 star333/domain.py > "$D/star-inputs.jsonl"; cmp star333/inputs.jsonl "$D/star-inputs.jsonl"
python3 star333/verify.py star333/inputs.jsonl star333/witnesses.jsonl
if [ "${1-}" = --fresh ]; then
  python3 star333/produce.py star333/inputs.jsonl > "$D/star-witnesses.jsonl"
  python3 star333/verify.py star333/inputs.jsonl "$D/star-witnesses.jsonl"
fi
