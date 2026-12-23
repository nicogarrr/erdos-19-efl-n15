#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
bash rebuild-base.sh
python3 f1_verify_55522_apendice_extra_v1.py < bank-5544.txt > bank-55522.txt
sha256sum -c BANK_SHA256
