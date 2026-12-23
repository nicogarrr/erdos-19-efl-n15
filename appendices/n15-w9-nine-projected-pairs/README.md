# W9 with nine projected pairs

Let A be the unique sextet in a 15-point finite linear space, with all other lines of size at most four. Project lines meeting the nine-point exterior W in at least two points onto W. Let P be the number of pairs in this projected space and let s(w) count the projected triples through w plus twice the projected quadruples through w.

**For P=9, every such space is properly line-colourable with at most 15 colours.** There is no restriction on the assignment of lifts to anchor rows. The proof splits by the minimum of s on W:

| Minimum | Conclusion and proof |
| --- | --- |
| 0 | [Impossible](minimum-zero/proof.md). |
| 1 | [Colourable](minimum-one/proof.md). |
| 2 | [Unique point with s=2, or no empty anchor row](minimum-two-restricted/proof.md); [empty rows and at most two unsaturated points with s=2](minimum-two-at-most-two-active/addendum-active.md); [empty rows and three unsaturated points with s=2](minimum-two-three-active/proof.md). |
| At least 3 | [Colourable](minimum-at-least-three/proof.md). |

The restricted minimum-two proof verifies that there are at most three points with s=2. If e is the number of empty anchor rows, b(w) counts lifted blocks through w, and a point with s=2 is called saturated when b(w)=6−e. These alternatives account for every minimum-two configuration. The minimum-zero and minimum-one cases were deposited earlier; the new parts are minimum two and higher.

Run `sha256sum -c SHA256SUMS` in each subdirectory except `minimum-two-at-most-two-active`, where the manifest is `ACTIVE-SHA256SUMS`. Run `python3 replay.py` with assertions enabled in the five subdirectories with that script and compare with `replay-receipt.txt`. The addendum uses `python3 active-controls.py` and compares with `active-receipt.txt`. The finite replays check projected geometries, pair compatibility, or arithmetic bounds as stated in their notes. They are not a census of lifts or full spaces.

The new minimum-two deposits use original reviewed archive SHA-256 values `8a3f2f78bf28ad580179d345315d33ec4f0f349294c61c50492423a2f25207b5`, `cf3862d909ad30e960a1d1a15927cc670cccefa956439d38596fcfb81d121042`, and `d3b205eaad01a5d362dbaeb357ab1f219a0935f76250934fe8eee9dced3c496b`, in the order shown in the table. The minimum-three-or-higher archive SHA-256 is `6caec1586819d883c11598effb0655c652fad60ca54f1f0c6ae6e13fca3be451`.

No conclusion is claimed for other values of P, general W9, or Erdős #19 as a whole.
