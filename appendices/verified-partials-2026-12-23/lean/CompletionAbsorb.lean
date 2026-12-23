module

public import Mathlib.Data.Finset.Card
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Fintype.Card

@[expose] public section

abbrev WPoint := Fin 8
abbrev WLine := Finset WPoint

def completion (core : Finset WLine) : Finset WLine :=
  core ∪ ((Finset.univ.powersetCard 2).filter
    fun L => ¬ ∃ e ∈ core, L ⊆ e)

def AvoidsPairs (M tr : Finset WLine) : Prop :=
  ∀ e ∈ M, ∀ t ∈ tr, ¬ e ⊆ t

/-- Pairs avoiding the triples are already remaining edges of
`completion tr`, so adding them to the core does not change the
completion.  Conversely, a marked pair inside a triple is a new line. -/
theorem completion_union_pairs_eq_iff {tr marks : Finset WLine}
    (htr : ∀ t ∈ tr, t.card = 3)
    (hmarks : ∀ m ∈ marks, m.card = 2) :
    completion (tr ∪ marks) = completion tr ↔ AvoidsPairs marks tr := by
  constructor
  · intro h e he t ht hsub
    have heL : e ∈ completion (tr ∪ marks) :=
      Finset.mem_union_left _ (Finset.mem_union_right _ he)
    rw [h] at heL
    simp only [completion, Finset.mem_union, Finset.mem_filter,
      Finset.mem_powersetCard] at heL
    rcases heL with hetr | ⟨-, hunc⟩
    · have := htr e hetr; rw [hmarks e he] at this; omega
    · exact hunc ⟨t, ht, hsub⟩
  · intro havoid
    ext L
    simp only [completion, Finset.mem_union, Finset.mem_filter,
      Finset.mem_powersetCard]
    constructor
    · rintro ((hL | hL) | ⟨⟨hsubu, hcard⟩, hunc⟩)
      · exact Or.inl hL
      · -- a mark avoiding tr is already a remaining edge
        refine Or.inr ⟨⟨Finset.subset_univ L, hmarks L hL⟩, ?_⟩
        rintro ⟨t, ht, hsub⟩
        exact havoid L hL t ht hsub
      · refine Or.inr ⟨⟨Finset.subset_univ L, hcard⟩, ?_⟩
        rintro ⟨t, ht, hsub⟩
        exact hunc ⟨t, Or.inl ht, hsub⟩
    · rintro (hL | ⟨⟨hsubu, hcard⟩, hunc⟩)
      · exact Or.inl (Or.inl hL)
      · by_cases hLm : L ∈ marks
        · exact Or.inl (Or.inr hLm)
        · refine Or.inr ⟨⟨Finset.subset_univ L, hcard⟩, ?_⟩
          rintro ⟨e, he, hsub⟩
          rcases he with het | hem
          · exact hunc ⟨e, het, hsub⟩
          · -- L ⊆ mark, both cards 2, so L = mark, contradiction
            have hEq : L = e :=
              Finset.eq_of_subset_of_card_le hsub
                (by rw [hmarks e hem, hcard])
            exact hLm (hEq ▸ hem)

#print axioms completion_union_pairs_eq_iff
