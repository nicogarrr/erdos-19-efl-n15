# A3211111 p=2 restricted A-side certificate

This appendix is a file-for-file extract of the A2 certificate and proof from the h9/k4 kit. The original whole-kit archive SHA-256 is `01f11400fafc5f5e2d94f24298ffff337a045c0291b40f193c0d4920f9ff2c52`; this reduced archive has a different hash. `ORIGINAL_COMPONENT_SHA256SUMS` records the selected component checksums from that kit. The two projected pairs are deleted unowned A pairs, with the retained triple row common to both, or with the triple-double projection pair disjoint from the other pair. The code checks exactly the two-pure-A-triple cases. No SAT requirement.

```sh
sha256sum -c ORIGINAL_COMPONENT_SHA256SUMS
python -S a2_domain_check.py
xz -dc a2-witnesses.bin.xz > /tmp/a321-witnesses.bin
c++ -O3 -std=c++17 a2_verify.cpp -o /tmp/a321-verify
/tmp/a321-verify a2-domain.txt /tmp/a321-witnesses.bin
```
