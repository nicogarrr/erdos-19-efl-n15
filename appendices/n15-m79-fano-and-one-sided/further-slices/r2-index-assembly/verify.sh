#!/usr/bin/env bash
set -euo pipefail

if (($# > 1)); then
  printf 'Usage: bash verify.sh [path/to/h1-k0-lean-kernel-sources.zip]\n' >&2
  exit 2
fi

root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
base_sha=47bbda12c59452f2001cb792ad642253d34ed230305cffdda3f0d26f0d951133
base_url=https://raw.githubusercontent.com/nicogarrr/erdos-19-efl-n15/5286970334063434aa36ce79987cf2e442a410d8/appendices/n15-m79-fano-and-one-sided/further-slices/pure-m79-colour-assembly/lean/sources-h1-k0/h1-k0-lean-kernel-sources.zip
axioms_sha=822aa5d2cd789e6d201529d40d56a5ee7b5f8af69008145a7880c83a1a65aad3

(cd "$root" && sha256sum --check SHA256SUMS)
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
if (($#)); then
  cp -- "$1" "$work/base.zip"
else
  curl --fail --silent --show-error --location --output "$work/base.zip" "$base_url"
fi
printf '%s  %s\n' "$base_sha" "$work/base.zip" | sha256sum --check -
mkdir "$work/project"
unzip -q "$work/base.zip" -d "$work/project"
cd "$work/project"
sha256sum --check --quiet SHA256SUMS
printf 'Base archive and its source manifest verified.\n'

module=EFLF3/WeakCut/R2GapIndexLedger.lean
check=checks/R2GapIndexLedgerAxioms.lean
if [[ -e "$module" || -e "$check" ]]; then
  printf 'Refusing to overwrite a base source.\n' >&2
  exit 1
fi
mkdir -p -- "$(dirname -- "$module")" "$(dirname -- "$check")"
cp -- "$root/$module" "$module"
cp -- "$root/$check" "$check"
version=$(lake env lean --version)
printf '%s\n' "$version"
if [[ "$version" != *'version 4.37.1,'* ]]; then
  printf 'Expected Lean version 4.37.1.\n' >&2
  exit 1
fi
mapfile -t modules < mathlib-imports.txt
lake exe cache get "${modules[@]}"
lake --wfail build +EFLF3.WeakCut.R2GapIndexLedger
lake env lean -DwarningAsError=true "$check" | tee "$work/axioms.txt"
printf '%s  %s\n' "$axioms_sha" "$work/axioms.txt" | sha256sum --check -
printf 'PASS: exact overlay signatures and axiom output match.\n'
