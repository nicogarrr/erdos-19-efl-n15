# k6/44: four deferrals, two unsupported quads

Exact given-cut scope: the 12 remaining two-quad cases with h9..13; see `PROOF.md`. The three-deferral and h8 cases are separate. No cut-existence claim.

```sh
sha256sum -c SHA256SUMS
bash replay.sh
```

This checks the exact crossing schedule domain from literal binary records, the h13 eight-colour W supplement from literal text records, and 12 full 79-line colourings. It needs xz, C++17 and Python 3. It does not run any producer or use SAT. `schedule-replay.txt` and `h13-w-replay.txt` are receipts.

`schedule-windows.jsonl` lists the exact half-open zero-based record and byte windows for the 35 bands ordered by deferred type, singleton count and canonical singleton/reserve configurations. Each 10-byte schedule holds 20 row-major 4-bit values, the lower nibble first: five rows by four hues, 0..7 for W and 8 for an omitted match. Within a band the singleton mark indices are generated in lexicographic combination order and canonical masks are selected under the stabilizer of both deferred matchings. For each accepted singleton mask, reserve masks are tested in increasing integer order modulo its stabilizer. Rows are the vacancies ordered by their reserve columns followed by the singleton rows ordered by their marked pair. The internal W labels are 0..7. The 12 literal full examples use A=0..6 and W=7..14 with window [0,12).

The optional deterministic data producers are `produce.cpp` with `domain.hpp`, and `h13_wgen.cpp`; each compiled program takes the output pathname. `produce_literal.py` optionally regenerates the full line controls with PySAT. None is imported or invoked during verification.
