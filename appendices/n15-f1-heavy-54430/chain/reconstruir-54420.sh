#!/bin/sh
set -eu
check() { printf '%s  %s\n' "$1" "$2" | sha256sum -c -; }
check 049bee4c6e194a788139052ca264cedde2b30a76d76342d4792e0dfcf9c97165 bank-54440.txt
python3 f1_verify_5443_extra_v1.py < bank-54440.txt > bank-5443-v1.txt
check d4fe7fc3760034cf880138b8c3372d505d5b171c1474efe88438c1638ba42b8f bank-5443-v1.txt
python3 f1_verify_5443_extra_v2.py < bank-5443-v1.txt > bank-5443-v2.txt
check eb50793b42aa680ec8a5f06a1a13a70604f8abf27a8e53eaae8745c925edc06c bank-5443-v2.txt
python3 f1_verify_54420_extra_v1.py < bank-5443-v2.txt > bank-54420.txt
check 42b624f14f9c667c9a044ff366d5e5172b4ef074d20643fdc7a53ab4b6c39566 bank-54420.txt
