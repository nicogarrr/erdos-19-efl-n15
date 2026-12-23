module

public import EFLF3.WeakCut.ColourAssembly

@[expose] public section

namespace EFLF3.WeakCut

/-- The extra triple either meets the nine-point subsystem in one point, or is disjoint. -/
inductive STS9Shape where
  | pendant | separate
  deriving DecidableEq, Repr

namespace STS9Shape

/-- Four parallel classes, in the labels of the coverage counterexample. -/
def parallelClasses : List (Finset Triple) :=
  [{{0,3,4}, {5,8,9}, {6,7,10}}, {{0,5,6}, {3,8,10}, {4,7,9}},
   {{0,7,8}, {3,6,9}, {4,5,10}}, {{0,9,10}, {3,5,7}, {4,6,8}}]

def extra : STS9Shape → Triple
  | .pendant => {0,1,2}
  | .separate => {1,2,11}

def triples (shape : STS9Shape) : Finset Triple :=
  insert shape.extra (parallelClasses.foldr (· ∪ ·) ∅)

def template (shape : STS9Shape) : Pack where
  triples := shape.triples
  card_triples := by cases shape <;> decide +kernel
  card_each := by cases shape <;> decide +kernel
  linear := by cases shape <;> decide +kernel

/-- The fifteen colour classes, from the 9|6 construction. No provenance claim
    is trusted by the proof: the classes are checked against `Pack.complete`. -/
def classes : STS9Shape → Fin 15 → Finset Triple
  | .pendant, 0 => {{0,3,4}, {1,14}, {2,13}, {5,8,9}, {6,7,10}, {11,12}}
  | .pendant, 1 => {{0,5,6}, {1,11}, {2,14}, {3,8,10}, {4,7,9}, {12,13}}
  | .pendant, 2 => {{0,7,8}, {1,13}, {2,12}, {3,6,9}, {4,5,10}, {11,14}}
  | .pendant, 3 => {{0,9,10}, {3,5,7}, {4,6,8}, {11,13}, {12,14}}
  | .pendant, 4 => {{1,12}, {2,11}, {13,14}}
  | .pendant, 5 => {{0,1,2}}
  | .pendant, 6 => {{2,10}, {6,14}, {7,13}, {8,12}, {9,11}}
  | .pendant, 7 => {{1,3}, {7,14}, {8,13}, {9,12}, {10,11}}
  | .pendant, 8 => {{0,11}, {1,4}, {2,3}, {8,14}, {9,13}, {10,12}}
  | .pendant, 9 => {{0,12}, {1,5}, {2,4}, {3,11}, {9,14}, {10,13}}
  | .pendant, 10 => {{0,13}, {1,6}, {2,5}, {3,12}, {4,11}, {10,14}}
  | .pendant, 11 => {{0,14}, {1,7}, {2,6}, {3,13}, {4,12}, {5,11}}
  | .pendant, 12 => {{1,8}, {2,7}, {3,14}, {4,13}, {5,12}, {6,11}}
  | .pendant, 13 => {{1,9}, {2,8}, {4,14}, {5,13}, {6,12}, {7,11}}
  | .pendant, 14 => {{1,10}, {2,9}, {5,14}, {6,13}, {7,12}, {8,11}}
  | .separate, 0 => {{0,3,4}, {1,14}, {2,13}, {5,8,9}, {6,7,10}, {11,12}}
  | .separate, 1 => {{0,5,6}, {2,14}, {3,8,10}, {4,7,9}, {12,13}}
  | .separate, 2 => {{0,7,8}, {1,13}, {2,12}, {3,6,9}, {4,5,10}, {11,14}}
  | .separate, 3 => {{0,9,10}, {3,5,7}, {4,6,8}, {11,13}, {12,14}}
  | .separate, 4 => {{1,12}, {13,14}}
  | .separate, 5 => {{1,2,11}}
  | .separate, 6 => {{0,1}, {2,10}, {6,14}, {7,13}, {8,12}, {9,11}}
  | .separate, 7 => {{0,2}, {1,3}, {7,14}, {8,13}, {9,12}, {10,11}}
  | .separate, 8 => {{0,11}, {1,4}, {2,3}, {8,14}, {9,13}, {10,12}}
  | .separate, 9 => {{0,12}, {1,5}, {2,4}, {3,11}, {9,14}, {10,13}}
  | .separate, 10 => {{0,13}, {1,6}, {2,5}, {3,12}, {4,11}, {10,14}}
  | .separate, 11 => {{0,14}, {1,7}, {2,6}, {3,13}, {4,12}, {5,11}}
  | .separate, 12 => {{1,8}, {2,7}, {3,14}, {4,13}, {5,12}, {6,11}}
  | .separate, 13 => {{1,9}, {2,8}, {4,14}, {5,13}, {6,12}, {7,11}}
  | .separate, 14 => {{1,10}, {2,9}, {5,14}, {6,13}, {7,12}, {8,11}}
  | _, _ => ∅

private def conflicts (shape : STS9Shape) (i : Fin 15) : Finset Triple :=
  (shape.classes i).filter fun L =>
    ((shape.classes i).filter fun M => L ≠ M ∧ (L ∩ M).Nonempty).Nonempty

private theorem no_conflicts (shape : STS9Shape) :
    ((Finset.univ : Finset (Fin 15)).biUnion shape.conflicts) = ∅ := by
  cases shape <;> decide +kernel

private theorem classes_disjoint (shape : STS9Shape) (i : Fin 15) :
    ∀ L ∈ shape.classes i, ∀ M ∈ shape.classes i, L ≠ M → L ∩ M = ∅ := by
  intro L hL M hM hne
  by_contra hs
  have hn : (L ∩ M).Nonempty := Finset.ne_empty_iff_nonempty.mp hs
  have hb : L ∈ ((Finset.univ : Finset (Fin 15)).biUnion shape.conflicts) :=
    Finset.mem_biUnion.mpr ⟨i, Finset.mem_univ i, Finset.mem_filter.mpr
      ⟨hL, ⟨M, Finset.mem_filter.mpr ⟨hM, hne, hn⟩⟩⟩⟩
  rw [no_conflicts] at hb
  exact Finset.notMem_empty _ hb

set_option maxRecDepth 10000 in
set_option maxHeartbeats 4000000 in
private theorem classes_cover (shape : STS9Shape) :
    shape.template.complete.lines ⊆ Finset.univ.biUnion shape.classes := by
  cases shape <;> decide +kernel

theorem colour_template (shape : STS9Shape) : EFLF3.Colourable15 shape.template.complete := by
  classical
  have h (L : Triple) (hL : L ∈ shape.template.complete.lines) : ∃ i, L ∈ shape.classes i := by
    obtain ⟨i, _, hi⟩ := Finset.mem_biUnion.mp (classes_cover shape hL)
    exact ⟨i, hi⟩
  let col (L : Triple) : Fin 15 := if hL : L ∈ shape.template.complete.lines then (h L hL).choose else 0
  have hcol (L : Triple) (hL : L ∈ shape.template.complete.lines) : L ∈ shape.classes (col L) := by
    simpa only [col, dite_eq_left hL] using (h L hL).choose_spec
  refine ⟨col, ?_⟩
  intro L M hL hM hne hLM heq
  have emp := classes_disjoint shape (col L) L (hcol L hL) M (heq ▸ hcol M hM) hne
  simp [emp] at hLM

end STS9Shape

/-- The point relabeling extends to pairs and preserves the colourability of
    the completion. This accounts for isolated vertices as well. -/
theorem Pack.colour_of_relabel (P Q : Pack) (e : Point ≃ Point)
    (he : Q.triples = P.triples.map e.finsetCongr.toEmbedding)
    (hp : EFLF3.Colourable15 P.complete) : EFLF3.Colourable15 Q.complete := by
  let rel := e.finsetCongr
  have hf (L : Triple) : rel L = L.map e.toEmbedding := rfl
  have hmem (L : Triple) : rel L ∈ Q.complete.lines ↔ L ∈ P.complete.lines := by
    have ht (X : Triple) : rel X ∈ Q.triples ↔ X ∈ P.triples := by
      rw [he]
      exact Finset.mem_map' _
    have hx : (∃ F ∈ Q.triples, rel L ⊆ F) ↔ ∃ F ∈ P.triples, L ⊆ F := by
      constructor
      · rintro ⟨F, hF, hsub⟩
        have hw : rel (rel.symm F) = F := rel.apply_symm_apply F
        rw [← hw] at hF hsub
        exact ⟨rel.symm F, (ht _).mp hF, Finset.map_subset_map.mp hsub⟩
      · rintro ⟨F, hF, hsub⟩
        exact ⟨rel F, (ht _).mpr hF, Finset.map_subset_map.mpr hsub⟩
    have hcard : (rel L).card = L.card := Finset.card_map _
    simp only [Pack.complete, Finset.mem_union, Finset.mem_filter, Finset.mem_powersetCard,
      Finset.subset_univ, true_and, ht, hx, hcard]
  obtain ⟨col, hc⟩ := hp
  refine ⟨fun L => col (rel.symm L), ?_⟩
  intro L M hL hM hne hi
  have h1 : rel.symm L ∈ P.complete.lines := (hmem _).mp (by simpa using hL)
  have h2 : rel.symm M ∈ P.complete.lines := (hmem _).mp (by simpa using hM)
  have hd : (rel.symm L ∩ rel.symm M).Nonempty := by
    obtain ⟨x, hx⟩ := hi
    obtain ⟨hxl, hxm⟩ := Finset.mem_inter.mp hx
    refine ⟨e.symm x, Finset.mem_inter.mpr ⟨?_, ?_⟩⟩
    · exact Finset.mem_map.mpr ⟨x, hxl, rfl⟩
    · exact Finset.mem_map.mpr ⟨x, hxm, rfl⟩
  exact hc h1 h2 (fun heq => hne (rel.symm.injective heq)) hd

/-- Pack-level rescue, deliberately not another given-cut band. -/
def Pack.STS9Rescued (P : Pack) : Prop :=
  ∃ (shape : STS9Shape) (e : Point ≃ Point),
    P.triples = shape.template.triples.map e.finsetCongr.toEmbedding

theorem Pack.colour_of_STS9Rescued (P : Pack) (h : P.STS9Rescued) :
    EFLF3.Colourable15 P.complete := by
  obtain ⟨shape, e, he⟩ := h
  exact shape.template.colour_of_relabel P e he shape.colour_template

theorem Pack.exists_weak_cut_and_colour_of_STS9Rescued (P : Pack) (h : P.STS9Rescued) :
    ∃ c : Cut, P.r c ≤ 2 ∧ EFLF3.Colourable15 P.complete := by
  obtain ⟨c, hc⟩ := P.exists_cut_aawCount_le_two
  exact ⟨c, hc, P.colour_of_STS9Rescued h⟩

/-- The alternate route applies only to a pack with a supplied successful
    case. There is intentionally no universal coverage assumption. -/
inductive Pack.ColourRoute (P : Pack) : Prop where
  | registered (c : Cut) (hc : P.Registered c)
  | sts9Rescue (h : P.STS9Rescued)

theorem Pack.exists_weak_cut_and_colour_of_route (P : Pack)
    (route : P.ColourRoute) (localClosures : RegisteredClosures) :
    ∃ c : Cut, P.r c ≤ 2 ∧ EFLF3.Colourable15 P.complete := by
  cases route with
  | registered c hc => exact ⟨c, P.registered_is_weak c hc, P.colour_of_registered c localClosures hc⟩
  | sts9Rescue h => exact P.exists_weak_cut_and_colour_of_STS9Rescued h

end EFLF3.WeakCut
