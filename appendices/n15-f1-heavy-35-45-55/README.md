# Erdős #19: one quintet, heavy counts five and three, four or five

Let a 15-point finite linear space have one quintet and all other lines of size at most four. At each quintet point, count the other lines of size at least three through it. Suppose one count is five, another is three, four or five, and each remaining count is zero or one. Then the lines admit a proper colouring with at most 15 colours. No further restriction is imposed on the lines wholly outside the quintet.

The [proof and replay instructions](f1_with_five_proof.md) use a flow criterion for all multiplicities of up to three single lifts at once. The base verifier and all witness supplements are included. Run Python and C++ with assertions active. Before replaying, check `sha256sum -c SHA256SUMS`. The final generated `ext5.txt` should have SHA-256 `d44abee13c540161ebb4030d28a7e6c76f7f7b002a9e99c489c72f485aa19578`.

The [receipt](f1_with_five_receipt.txt) covers 4,919 exterior cores per case, with zero failures. The pairs of heavy counts `(3,5)`, `(4,5)`, and `(5,5)` have respectively 24,672,416 / 7,030,858, 18,255,653 / 3,263,905, and 961,314 / 86,559 marked pairs / orbit representatives. These are not counts of complete nonisomorphic spaces. Other pairs of heavy counts and three or more heavy rows are outside this result.
