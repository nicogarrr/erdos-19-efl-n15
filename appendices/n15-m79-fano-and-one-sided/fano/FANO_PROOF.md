# The Fano-subsystem slice of the pure 79-line problem

Candidate for private independent review, 23 December 2026. Let a linear space on 15 points have exactly 13 lines of size three and no larger line. If seven of its triples form a Fano plane, all 79 lines of the space admit a proper colouring with at most 15 colours. This addresses the Fano-subsystem slice within each of `079/00/13.0.0…` and `079/01/13.0.0…`. It is not a whole-key result. The proof actually needs no separate assumption on the number of points outside the long-line support. It does not use the matching6 theorem.

## 1. Geometry and the eight-point certificate

Let A be the seven points of the Fano plane and W the remaining eight. Every pair of A points already belongs to an A triple. Each of the other six triples is therefore pure in W or has one point in A and two in W. Call the latter a lifted triple and its pair in W a mark. Let h be the number of lifted triples and q=6−h. On W take its q pure triples and all other pairs as lines, treating the h marks as pairs in this temporary space. The marked pairs are different and none belongs to a pure triple, by pair uniqueness. Two lifted triples through the same A point use disjoint pairs in W. Thus at most four lift marks belong to one A point.

**Certified small lemma.** For every collection of q pair-linear triples on eight points and h=6−q distinct marked pairs not owned by those triples, the completion on W has a proper eight-colouring with all marked pairs of different colours. This is the only finite computation in the argument. The included certificate covers every marked orbit for q=0,…,6 and supplies a literal proper colouring in each orbit. No restrictions on which pairs are marked beyond the stated conditions were used.

## 2. Align the W palette with A

Fix that W colouring, naming its eight colours temporarily without reference to A. Choose an eighth colour e that is absent at at least one point of W: this is always possible, since the incidences over all W colour classes total 3q+2(28−3q)=56−3q<64. If q=0, choose e to be a colour absent at the most W points.

Assign the remaining seven colours bijectively to the seven Fano lines. For every marked colour other than e, its Fano line must avoid its lift's point a in A. These constraints are on distinct colours from the small lemma. Each colour has four eligible lines since precisely three Fano lines contain a. Any set of constraints from at least two different A points has a union of at least six eligible lines: any two of those points share precisely one Fano line. A set with the same A point has size at most four by the disjoint mark pairs, and there are at most six constraints overall. Hall gives distinct eligible lines to constrained colours, and an arbitrary bijection completes the remainder. If e itself is a lift colour, its placement is already legal since e is on no Fano line.

Use the chosen colours on A's Fano lines and retain W's colours, replacing each marked pair by its lifted triple with the same colour. These assignments are proper: on W they are unchanged, and at each a in A a lifted triple avoids the colours of all Fano lines through a. Different lifted triples use different colours globally. No uncoloured cross-pair has yet been assigned a colour.

## 3. Absorb one cross-pair at each unlifted A point

An A point is unlifted if no lifted triple contains it. All its eight pairs to W are genuine. Let U be the unlifted A points. Form the bipartite compatibility graph from U to W: a pair is eligible if at least one of the first eight colours is absent at both endpoints. We verify Hall for S⊆U.

* For |S|=1, e is absent at the A point and at some W point.
* For 2≤|S|≤3, at most one colour is present at every point of S. Indeed at an unlifted A point the only used colours are the three Fano line colours; two A points occur together on exactly one Fano line. If q>0, each point on a pure W triple is incident to at most six of the temporarily coloured W lines, so it misses at least two colours. The three points of any such triple are all in the combined neighbourhood of S. If q=0, W is temporarily K8 with a proper eight-edge-colouring, so each W point misses exactly one colour. The eight missing-colour class sizes sum to eight. Since e has maximum size and is absent at every point of S, any other single missing-colour class has size at most four. The union neighbourhood is therefore at least four, because the only points possibly excluded are the ones whose missing colour is present at every point of S.
* For |S|≥4, every W point has some missing colour. Each palette colour is present at at most three points of S: the colour e is on no Fano line, and the other colours are each on just one Fano line. So every W point is in the combined neighbourhood.

Choose a matching covering U and give each pair a compatible colour from the eight used colours. Repeating a colour on different pairs is permitted because the pairs are a matching. At an unlifted A point the residual cross-degree is now seven; at a lifted A point it is at most six because two distinct W contacts were used by each lift. Every W point has residual cross-degree at most seven since |A|=7. The only uncoloured lines are those residual genuine A–W pairs. König's edge-colouring theorem gives at most seven fresh colours, for a total of at most 15.

## 4. Replay and limits

Build `g++ -O3 -std=c++17 fano_rainbow.cpp -o fano_rainbow` and run `./fano_rainbow > replay.tsv 2> replay-producer.txt`. Compare `replay.tsv` with `fano_rainbow_cert.tsv`. Independently run `python3 verify_fano_rainbow.py fano_rainbow_cert.tsv` without `-O`.

The producer builds pure triple pack orbits by adding a triple and canonicalising under all 8! point permutations. For each pack it acts on marked subsets by that pack's automorphisms. It writes `(q, triple-mask, marked-pair-mask, mark-orbit-size, colours)`; triple-mask and pair-mask indices are sorted by their integer point masks, with point i represented by `1<<i`. The listed colours apply to the marks first in increasing index, pure triples next, then unmarked genuine pairs in increasing index. Mark colours are preassigned distinct labels, and the solver completes the literal line conflict graph.

The verifier regenerates all labelled pure packs directly, not by canonical augmentation. It checks no pure orbit is missed or repeated by reconstructing its full point-permutation orbit, then checks disjoint marked orbits of valid marks, each exact cardinality, and total size `binom(28−3q,6−q)` for each pure representative. It independently checks each literal colouring and distinct mark colours. The output gives 1,221 orbits of small auxiliary inputs. They are not orbits of full order-15 spaces, and neither the proof nor the count covers a geometry without a Fano subsystem. The applicability to a given full space does not require choosing a unique Fano subsystem.
