# F1 on 15 points with one quintet, three triples and ten quadruples

Every finite linear space on 15 points with exactly one line of size five, three of size three, ten of size four, and no larger line admits a proper 15-line-colouring. The remaining 26 lines are pairs, so the total is 40. Let z count points on no line of size at least three. The certificate enumerates 2,208,399 isomorphism classes: 2,208,324 at z=0 and 75 at z=1. No other z occurs for this profile. The result does not cover any other profile.

- `040/00/3.10.1.0.0.0.0.0.0.0.0.0.0` (z=0)
- `040/01/3.10.1.0.0.0.0.0.0.0.0.0.0` (z=1)

## Why the check proves this claim

Removing any one of the three triples and restoring its three pairs produces a space in the exact, independently checked (2,10) parent census. The value of z can change; the replay therefore uses all 623,394 parent classes, not just parents with the target z. Conversely, every triple of points whose three pairs are present as pair lines can replace those three pair lines. This preserves exactly one line through each point pair. The replay enumerates every such extension of every parent, independently of the code that generated the witness file.

A signature records the sets of long lines that meet at each shared point; it then determines the remaining private points of each line and the uncovered pairs. Relabelling long lines of the same size accounts for isomorphisms, so the verifier canonicalises signatures under those label permutations. It rejects duplicate target signatures. The union of the coverage shards must equal the exact target signature set, with contiguous parent windows; the number of hits in different shards cannot be added. The separate literal replay reconstructs all lines, counts all 105 pair owners in each class, and checks that incident lines have different colours and every colour belongs to the allowed palette of 15.

## Inputs and final checks

* The pinned `replay/` directory contains the replay scripts and both compressed parent parts. Its `INPUT-SHA256SUMS` verifies the inputs.
* Concatenated uncompressed parent `parent.tsv` (A then B): SHA-256 `8d9eae0051cfcffe56625c071acc7500ce17122e680994c9e27ad6cfc8193077`.
* Final uncompressed witness `witnesses.tsv`: SHA-256 `c5eddeb33eee890013a0271e0b29584c43900904bdd137989fa1125c32007062`. This is a separate output, not a member of the source archive or the receipt bundle.
* Independent receipt archive: SHA-256 `4d9cfab4f719f2487c8cc14329df526245f0ce893567cdb24a0dea0198332606`. Its manifest is `6accbe52badb9f087d7123b2bbef9ffd9dc4adbce05ecf65804839ac28165187`. The independent replay was audited against the producer's outputs. Receipt files are audit evidence, not a replacement for the literal input or executable replay.
* Expected aggregate coverage receipt: SHA-256 `8675cbe3c8ebf387ff1bcf7054f98de83d2c5c49c1f1a09b0d2666ba8d27ebec`. The 32 parent windows exactly cover [0,623394).
* Expected aggregate literal receipt: SHA-256 `3fa7fe1a8bab98aec29e6f8e24055f04a0fe3c158d40e0ac9f57b35cca87277f`. The 23 witness windows exactly cover [0,2208399), with 231,881,895 pair-owner checks and 234,090,294 point-colour incidences.

## Replay the fixed witnesses (no C++ or recolouring)

Requires Python 3.10+ standard library with assertions enabled, Bash, GNU coreutils/findutils and xz. From the pinned `replay/` directory, save the exact uncompressed final witness as `out-signed/witnesses.tsv`. The next commands rebuild and check the parent, replay both verifiers on the fixed witness, and check the aggregate receipts. There is no need to rerun the producer.

```bash
set -euo pipefail
export LC_ALL=C
unset PYTHONOPTIMIZE
out="$PWD/out-signed"
sha256sum -c INPUT-SHA256SUMS
(cd "$out" && printf '%s  witnesses.tsv\n' c5eddeb33eee890013a0271e0b29584c43900904bdd137989fa1125c32007062 | sha256sum -c -)
test "$(wc -l < "$out/witnesses.tsv")" -eq 2208399
mkdir -p "$out/checks"
xz -dc f1-q10-t2-A.tsv.xz f1-q10-t2-B.tsv.xz > "$out/parent.tsv"
(cd "$out" && printf '%s  parent.tsv\n' 8d9eae0051cfcffe56625c071acc7500ce17122e680994c9e27ad6cfc8193077 | sha256sum -c -)
for ((lo=0; lo<623394; lo+=20000)); do
  hi=$((lo+20000)); if ((hi>623394)); then hi=623394; fi
  printf '%d\t%d\n' "$lo" "$hi"
done > "$out/coverage-windows.tsv"
xargs -r -n 2 -P 2 bash ./certify.sh --coverage "$out" < "$out/coverage-windows.tsv"
cover=(); while read -r lo hi; do cover+=("$out/checks/coverage-$lo.seen"); done < "$out/coverage-windows.tsv"
python3 verify_augment_shards.py 3 10 "$out/witnesses.tsv" "$out/parent.tsv" "${cover[@]}" | tee "$out/coverage-receipt.txt"
for ((lo=0; lo<2208399; lo+=100000)); do
  hi=$((lo+100000)); if ((hi>2208399)); then hi=2208399; fi
  printf '%d\t%d\n' "$lo" "$hi"
done > "$out/literal-windows.tsv"
xargs -r -n 2 -P 2 bash ./certify.sh --literal "$out" < "$out/literal-windows.tsv"
literal=(); while read -r lo hi; do literal+=("$out/checks/literal-$lo.receipt"); done < "$out/literal-windows.tsv"
python3 verify_augment_literal.py 3 10 "$out/witnesses.tsv" --receipts "${literal[@]}" | tee "$out/literal-receipt.txt"
(cd "$out" && sha256sum -c <<'HASHES'
8675cbe3c8ebf387ff1bcf7054f98de83d2c5c49c1f1a09b0d2666ba8d27ebec  coverage-receipt.txt
3fa7fe1a8bab98aec29e6f8e24055f04a0fe3c158d40e0ac9f57b35cca87277f  literal-receipt.txt
HASHES
)
```
