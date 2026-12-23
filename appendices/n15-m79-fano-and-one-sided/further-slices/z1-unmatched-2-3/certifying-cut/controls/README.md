# Pure m79, z=1 and maximum triple degree 6: cut-union controls

Two nonisomorphic 15-point pair-linear triple packings: `model-a.json` and `model-b.json`. Each has the six triples (0,1,2), (0,3,4), ..., (0,11,12) through root 0, one additional supported point 13, and one unsupported point 14. The sorted triple-degree multisets differ. Each geometry has 13 triple lines and 66 genuine pair lines, and the verifier finds no Fano subsystem.

`verify.py` enumerates precisely all 6,435 seven-element A shores, without quotienting by symmetries. For every A it records the four literal triple lists, its load vectors, h/k/p/q/e, T, profile, and the following distinct predicate families. `given` means the concretely specified matrix, using T where the deposited h=6–7/k=4 proof requires it. `public_extra` adds the other deposited unilateral cut and virtual bridge rows omitted from the matrix. `optimistic_extra` allows the unsettled relaxed interpretation without T for unilateral h=6–7/k=4. `transfer_extra` records the additional composition proved below. `bridge_raw` is the raw endpoint condition, and `bridge_necessary` adds a necessary T check; neither implies the existence of an eight-colour stage by itself.

Replay with Python 3, assertions enabled:

```
python3 verify.py model-a.json --cuts replay-a.tsv > replay-a.json
cmp cuts-a.tsv replay-a.tsv && cmp receipt-a.json replay-a.json
python3 verify.py model-b.json --cuts replay-b.tsv > replay-b.json
cmp cuts-b.tsv replay-b.tsv && cmp receipt-b.json replay-b.json
sha256sum -c SHA256SUMS
```

| Model | Unilateral cuts | Exactly one AAW | Expanded explicit matrix incl. relaxed h=6–7/k=4 | New transfer cuts | Raw bridge candidates | Raw bridge with T |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| A | 12 | 102 | 0 | 37 | 77 | 65 |
| B | 4 | 111 | 0 | 48 | 77 | 73 |

**Scope:** No cut in either model lands in the explicit union before the new transfer. These are controls against coverage by that explicit union, not counterexamples to the full bridge, 15-colourability, or Erdős #19. They in fact have positively covered cuts by the following composition. The witness cut for A has A={0,5,6,7,8,12,14}, h=9, k=3, p=2, q=1, e=2, T, profile 321111. For B take A={0,1,5,6,7,8,14}, h=8, k=2, p=q=2, e=2, T, profile 311111. The receipts show literal cuts, not a census of any parent class.

## Transfer to the eight-colour virtual bridge

Replace the exceptional AAW by its three pairs. The virtual geometry is unilateral with p+q+h=12, and the incidence data for the two local systems are unchanged: the replaced A pair becomes a local unowned pair, and the two replaced cross pairs are ordinary virtual genuine pairs. The required first stage is a proper eight-colouring of the local cores with lifts restored and one cross pair absorbed at every empty A row. No absorbed cross pair is incident to either A endpoint of the exceptional triple because both are in AWW rows.

The deposited `two-repeat-h6-h8/TWO_REPEAT_PROOF.md` supplies just this stage for 6<=h<=8, k=2 and T: the W finite domain uses q+h<=13, and the A check is local to the pure A pack and the prescribed slot type. With h=7 and k=3 use `further-slices/h7-three/PROOF-H7-K3.md`: the W q levels 0..6 include the virtual q<=5, and the A lemma is again local. For h=8,9 and k=3 use `three-repeat-h8-h9/THREE_REPEAT_PROOF.md`: its W domain uses q+h<=13 and the prescribed repeat pattern, and its A lemma is local under T. In each case q+h<=12 here, and the construction up to the bipartite residual is the required first stage. Thus for these bands, in an exactly-one-AAW cut, e=2 and T imply applicability of the deposited two-touched-endpoints bridge. The h=9/k=2 and h=10/k=3 constructions start with nine colours and are deliberately not part of this argument.

Also, T is necessary for any first stage of this particular kind: before any absorptions, the complete A core contributes 6−t_A(a) lines through a and the restored AWW lifts contribute h_a additional lines there. All of them must get different colours from the eight-colour first palette, giving h_a<=2+t_A(a). This necessity alone is not a sufficiency claim. The reference summary was separately replayed on the provided hill-z0 and two no-unilateral-cut controls.
