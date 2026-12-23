# Replay and integrity checks

This directory preserves the original producer kit and auditor sources without edits. Start with `sha256sum -c SHA256SUMS`. The official archive contains the source, plan and all checks needed to regenerate the raw t=4 files from the exact published t=3 parent. To check only the run's small metadata files without running the geometry or colour searches:

```sh
python3 verify_claim_receipts.py f1-q10-t4-oracle-private.tar.xz f1-q10-t4-audit-receipts.tar.gz
```

This step compares the exact producer TAR with its pin, complete ranges, counts and artifact manifest. It does not constitute an independent replay.

## Replay from the original producer kit

Extract `f1-q10-t4-oracle-private.tar.xz` into a fresh directory. `README.md` inside the kit lists the exact command and the parent SHA. Use the published instructions linked in the package index to reproduce the six-part parent TSV. The kit will generate two TSVs that match the output pins in the package index. It needs Python 3.10+, g++, GNU sort, and at least 10 GiB free in a fresh output directory.

## Independent verifier G

Work in a new directory and put `coverage.tsv`, `literal.tsv`, `SUMMARY.json`, and `MANIFEST.tsv` from `f1-q10-t4-audit-receipts.tar.gz` there. Place the exact t=3 parent at `t3/witnesses.tsv`; first verify its digest against the package index. Set `SOURCES` and `KIT` to the absolute paths of `auditor-G-sources` and the extracted producer kit. Compile with assertions enabled, not `-DNDEBUG`, and run Python without `-O`.

```sh
set -euo pipefail
mkdir out
g++ -std=c++20 -O3 "$SOURCES/audit_cover.cpp" -o audit-cover
g++ -std=c++20 -O3 "$SOURCES/merge.cpp" -o merge
g++ -std=c++20 -O3 "$SOURCES/literal.cpp" -o literal
./literal 3 t3/witnesses.tsv
python3 "$SOURCES/windows.py"
./merge out/s*.tsv | LC_ALL=C sort > local-domain-lex.tsv
printf '%s  %s\n' 13ed36ca8a315142ee7cbc6e52ff8bdf423c24a9bdf99ac58d1e18abdcc47b1f local-domain-lex.tsv | sha256sum -c -
```

The independent coverage driver checks each parent fragment and target signature-window digest. `merge` performs numeric-order deduplication first; `LC_ALL=C sort` then restores the producer's byte order. The literal checker takes an exact committed witness TSV, whether regenerated or supplied. The auditor's deterministic regeneration driver is pinned and unmodified; it expects a **new, otherwise unused** scratch directory exactly at `/tmp/gt4-muse`. If that name is already occupied, do not replace its files: run only the literal checker against an exact witness TSV instead, or use a separate private execution environment. Keep the files from earlier runs intact.

```sh
mkdir /tmp/gt4-muse
g++ -std=c++17 -O3 "$KIT/signature_input.cpp" -o /tmp/gt4-muse/signature_input
g++ -std=c++17 -O3 "$KIT/colour.cpp" -o /tmp/gt4-muse/colour
python3 "$SOURCES/reproduce.py" 0 83
cat /tmp/gt4-muse/w-{00..82}.tsv > witnesses.tsv
printf '%s  %s\n' 6740c75a67b589e027b4674c6a5939e547dcff634a357dfa1731b41b6e51090d witnesses.tsv | sha256sum -c -
python3 "$SOURCES/literals.py" witnesses.tsv
```

The deterministic driver checks the complete 83-window commitments before the independent reader checks all pair owners and point-colour conflicts. The independent literal reader also accepts the separately bundled 21 z=1 witnesses from the producer kit.
