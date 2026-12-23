module

public import EFLF3.WeakCut.ColourAssembly

@[expose] public section

namespace EFLF3.WeakCut

/-- Twelve triples on nine points, with the remaining triple meeting those
    nine points in zero or one point. The `Pack` linearity condition forces
    the twelve triples to cover all pairs of the nine points. -/
def Pack.STS9PlusOne (P : Pack) : Prop :=
  ∃ (S : Finset Point) (e : Triple), S.card = 9 ∧ e ∈ P.triples ∧
    (P.triples.filter (fun t => t ⊆ S)).card = 12 ∧ (e ∩ S).card ≤ 1

/-- Only the high bands are needed; the h=7 bands and r=0/1 closures are
    not dependencies of this implication. -/
theorem Pack.colour_of_high_r2_cut (P : Pack) (c : Cut)
    (hr : P.r c = 2) (hh : 8 ≤ P.h c)
    (highClosures : ∀ b : R2Band, 8 ≤ b.parameters.h → b.Closure) :
    EFLF3.Colourable15 P.complete := by
  obtain ⟨b, hb⟩ := P.r2_high_registered c hr hh
  have heq : P.h c = b.parameters.h := hb.2.1
  have hb8 : 8 ≤ b.parameters.h := by rw [← heq]; exact hh
  exact highClosures b hb8 P c hb

/-- Logical assembly only. The outside census, local proofs and the two
    exceptional colourings are explicit premises, not Lean axioms or
    terms silently inferred from external replay. -/
theorem Pack.colour_of_high_r2_or_sts9 (P : Pack)
    (coverage : ∀ Q : Pack, Q.STS9PlusOne ∨ ∃ c : Cut, Q.r c = 2 ∧ 8 ≤ Q.h c)
    (highClosures : ∀ b : R2Band, 8 ≤ b.parameters.h → b.Closure)
    (exceptionColour : ∀ Q : Pack, Q.STS9PlusOne → EFLF3.Colourable15 Q.complete) :
    EFLF3.Colourable15 P.complete := by
  rcases coverage P with hS | ⟨c, hr, hh⟩
  · exact exceptionColour P hS
  · exact P.colour_of_high_r2_cut c hr hh highClosures

end EFLF3.WeakCut
