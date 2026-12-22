# Erdős Problem #19: F3 path, signature (0,0,0)

Author: **Nicolás Iglesias García** ([contact](mailto:nicoiglesiasgarcia10@gmail.com)).

Consider order 15 with exactly three quintets, no longer line and a path of distinct quintet intersections. There are no private transversal triples. The first proof covers at most one long exterior line meeting one of the three private points of the middle quintet, with 2,308 literal controls. The extension removes the numerical limit: it covers any proper precolouring of the exterior lines through those three private points using the two end-anchor colours and one ordinary colour, with each end-anchor colour excluded from the private points of its own end quintet. At each exterior centre, its three incidences permute the three colours, and a common line must agree at both ends. At most 36 assignments need testing. The remaining case has no compatible precolouring of this kind. The extension does not close the signature, other F3 geometries or order 15.

Run `sha256sum -c SHA256SUMS`, then `python3 at-most-one-zero-long-control.py` and `python3 three-color-zero-precolor-control.py` in this directory. The extension's receipt covers 1,756 controls, including examples with two through six long exterior lines meeting the middle private points. These are examples, not a census. The shared helper stays beside both controls.
