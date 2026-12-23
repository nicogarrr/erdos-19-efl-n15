#!/bin/sh
set -eu
cd "$(dirname "$0")/chain"
check(){ printf '%s  %s\n' "$1" "$2" | sha256sum -c -; }
step(){ python3 "f1_verify_$1_extra_$2.py" < "$3" > "$4"; check "$5" "$4"; }
gzip -t f1_isolated_colours.json.gz f1_isolated_augmentations.bin.gz bank-523-v2.txt.gz
python3 f1_isolated_verify.py
python3 f1_verify_automorphisms.py
gzip -dc bank-523-v2.txt.gz > bank-523-v2.txt
check a2d7b0aec5d16166562188302c547235279afb4cdde135b11aa44aaf868bc3fc bank-523-v2.txt
step 32210 v1 bank-523-v2.txt bank-32210.txt de99d9406c8b5056e7f9125fe91792e19f7ab9880a92d808689179d17be9d059
step 33200 v1 bank-32210.txt bank-33200.txt 15935de577b63be3e040ab04ee0fe53773a9940381006709b736ff52fc58a466
step 33210 v1 bank-33200.txt bank-33210.txt 3db3246c0b1bfbb47349bd69e0a44305df728e8f9958afe4b9942b3b1c482c9e
step 33300 v1 bank-33210.txt bank-33300.txt e2ca427ca9b76849870191c88c5493631077e6b682942796f5b163ac84601807
python3 f1_verify_43200_extra_v1.py < bank-33300.txt > bank-43200-v1.txt
check 0e37bfc57d1e0e17c6aa23a9ec3448c59a1d877f5f87a29a0c775351e0070d50 bank-43200-v1.txt
step 43200 v2 bank-43200-v1.txt bank-43200-v2.txt 04174db9d39800d6c37707c03f38ca2570bdef04bfb843b587ea831f97807fbe
step 54440 v1 bank-43200-v2.txt bank-54440.txt 049bee4c6e194a788139052ca264cedde2b30a76d76342d4792e0dfcf9c97165
sh reconstruir-54420.sh
