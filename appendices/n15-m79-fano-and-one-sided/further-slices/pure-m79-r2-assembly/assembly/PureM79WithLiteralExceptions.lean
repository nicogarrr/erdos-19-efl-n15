module

public import EFLF3.WeakCut.STS9LiteralColourings

@[expose] public section

namespace EFLF3.WeakCut

/-- Preservation of the completed line set under a relabelling. -/
theorem Pack.mem_complete_map_iff (P Q : Pack) (e : Point ≃ Point)
    (h : P.triples.image (fun T => T.map e.toEmbedding) = Q.triples) (L : Triple) :
    L.map e.toEmbedding ∈ Q.complete.lines ↔ L ∈ P.complete.lines := by
  have htr (T : Triple) : T.map e.toEmbedding ∈ Q.triples ↔ T ∈ P.triples := by
    rw [← h, Finset.mem_image]
    constructor
    · rintro ⟨X, hX, hEq⟩
      exact (Finset.map_injective _ hEq) ▸ hX
    · intro hT
      exact ⟨T, hT, rfl⟩
  have howner : (∃ X ∈ Q.triples, L.map e.toEmbedding ⊆ X) ↔
      ∃ X ∈ P.triples, L ⊆ X := by
    constructor
    · rintro ⟨X, hX, hx⟩
      rw [← h, Finset.mem_image] at hX
      obtain ⟨Y, hY, rfl⟩ := hX
      exact ⟨Y, hY, Finset.map_subset_map.mp hx⟩
    · rintro ⟨X, hX, hx⟩
      exact ⟨X.map e.toEmbedding, (htr X).2 hX, Finset.map_subset_map.mpr hx⟩
  simp only [Pack.complete, Finset.mem_union, Finset.mem_filter, Finset.mem_powersetCard,
    Finset.subset_univ, true_and, Finset.card_map, htr, howner]

/-- A 15-colouring transfers back across a triple-pack relabelling. -/
theorem Pack.colourable_of_triple_iso (P Q : Pack) (e : Point ≃ Point)
    (h : P.triples.image (fun T => T.map e.toEmbedding) = Q.triples)
    (hc : EFLF3.Colourable15 Q.complete) : EFLF3.Colourable15 P.complete := by
  obtain ⟨f, hf⟩ := hc
  refine ⟨fun L => f (L.map e.toEmbedding), ?_⟩
  intro L M hL hM hne hint
  have hmL := (P.mem_complete_map_iff Q e h L).2 hL
  have hmM := (P.mem_complete_map_iff Q e h M).2 hM
  have hmne : L.map e.toEmbedding ≠ M.map e.toEmbedding :=
    fun heq => hne (Finset.map_injective _ heq)
  obtain ⟨v, hv⟩ := hint
  have hvL := (Finset.mem_inter.mp hv).1
  have hvM := (Finset.mem_inter.mp hv).2
  exact hf hmL hmM hmne ⟨e v, Finset.mem_inter.mpr
    ⟨Finset.mem_map.mpr ⟨v, hvL, rfl⟩, Finset.mem_map.mpr ⟨v, hvM, rfl⟩⟩⟩

/-- The coverage input now specifies an actual relabelling to one of the
    literal exceptions, as checked by the external census. Lean itself
    establishes their colourings and transfers them to the input pack. -/
theorem Pack.colour_of_high_r2_or_literal_sts9 (P : Pack)
    (coverage : ∀ Q : Pack, (∃ c : Cut, Q.r c = 2 ∧ 8 ≤ Q.h c) ∨
      ∃ e : Point ≃ Point,
        (Q.triples.image (fun T => T.map e.toEmbedding) = pendantPack.triples ∨
         Q.triples.image (fun T => T.map e.toEmbedding) = disjointPack.triples))
    (highClosures : ∀ b : R2Band, 8 ≤ b.parameters.h → b.Closure) :
    EFLF3.Colourable15 P.complete := by
  rcases coverage P with ⟨c, hr, hh⟩ | ⟨e, hp | hd⟩
  · exact P.colour_of_high_r2_cut c hr hh highClosures
  · exact P.colourable_of_triple_iso pendantPack e hp pendantPack_colourable
  · exact P.colourable_of_triple_iso disjointPack e hd disjointPack_colourable

end EFLF3.WeakCut
