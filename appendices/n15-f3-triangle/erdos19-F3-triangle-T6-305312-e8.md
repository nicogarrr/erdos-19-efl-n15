# F3 triangle, T=6, core 305312, exactly eight exterior long lines

Nicolás Iglesias García, 22 December 2026. The result covers only core 305312 at order 15 with exactly eight exterior long lines. The 12 consecutive intervals cover all 1,381 first-layer rows. Of 84,358,894 marked profiles, 22,182 are in the earlier cut with at most one non-J exterior line; all 84,336,712 outside that cut were checked literally for correct pair owners and proper incidence colours. There were 29 construction retries before verified success and no failed profile. The result does not include e≥9 or other cores.

All 12 intervals have independent favourable verdicts. The first eleven have prior separate reports, indexed by interval and stdout SHA-256; the twelfth has a fresh independent replay and Burnside count, 6,851,723 net and 1,923 overlapping. The full table reconciliation matches production row by row and is distinct from an independent rerun of all twelve windows. The W1 independent code, Burnside output and replay are included, as are the W12 reconciliation and independent Burnside rows.


[Audit archive: source, twelve verdict references, reconciled receipts and reproducibility checker](erdos19-F3-triangle-T6-305312-e8-audit.zip).

## Reproduction

`sha256sum -c SHA256SUMS` verifies the archive. Run `python3 reconcile.py` to reconstruct the assembly receipt and W12 row table. W12 colour and domain receipts were independently reproduced byte-for-byte; the two identical pairs are stored with replay aliases for the checker. The 11 earlier verdicts are indexed in `source/independent-review/status.tsv` using public receipt digests, not private identifiers.

The original producer ZIP is retained unchanged, SHA-256 `04c97a5a3cb2bac86f512a38d7791b234d3288fbcb5ee7daa1c536526a4ee00f`. Its initial readme and status snapshot predated the W11 and W12 audit results. This release replaces those two status files and regenerates the manifests while preserving the mathematical sources and producer receipt bytes unchanged.
