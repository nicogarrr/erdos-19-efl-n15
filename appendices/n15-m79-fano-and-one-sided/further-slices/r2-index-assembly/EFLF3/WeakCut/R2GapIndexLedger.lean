module

public import EFLF3.WeakCut.ColourAssembly

@[expose] public section

namespace EFLF3.WeakCut

/-- Numeric slots of the exact list used by the `r=2` classifier. -/
abbrev R2Gap.Index := Fin R2Gap.all.length

def R2Gap.atIndex (i : R2Gap.Index) : R2Gap := R2Gap.all[i]

def R2Gap.IndexedClosures (done : Finset R2Gap.Index) : Prop :=
  ∀ i ∈ done, (R2Gap.atIndex i).Closure

def R2Gap.PendingClosures (done : Finset R2Gap.Index) : Prop :=
  ∀ i ∉ done, (R2Gap.atIndex i).Closure

/-- Enrolling a slot needs a proof at that exact slot. There is no constructor
from a witness flag, an external certificate, or a single pure split. -/
theorem R2Gap.IndexedClosures.insert {done : Finset R2Gap.Index}
    (existing : R2Gap.IndexedClosures done) (i : R2Gap.Index)
    (proof : (R2Gap.atIndex i).Closure) : R2Gap.IndexedClosures (insert i done) := by
  intro j hj
  rcases Finset.mem_insert.mp hj with hji | hdone
  · exact hji ▸ proof
  · exact existing j hdone

theorem R2Gap.IndexedClosures.empty : R2Gap.IndexedClosures ∅ := by
  simp [R2Gap.IndexedClosures]

theorem R2Gap.IndexedClosures.union {a b : Finset R2Gap.Index}
    (ha : R2Gap.IndexedClosures a) (hb : R2Gap.IndexedClosures b) :
    R2Gap.IndexedClosures (a ∪ b) := by
  intro i hi
  rcases Finset.mem_union.mp hi with h | h
  · exact ha i h
  · exact hb i h

/-- Bridge literal numeric indices and the membership used by the classifier. -/
theorem R2Gap.indexed_iff_membership :
    (∀ i : R2Gap.Index, (R2Gap.atIndex i).Closure) ↔
      (∀ g ∈ R2Gap.all, g.Closure) := by
  constructor
  · intro h g hg
    obtain ⟨i, hi⟩ := List.mem_iff_get.mp hg
    exact hi ▸ h i
  · intro h i
    exact h (R2Gap.atIndex i) (List.getElem_mem ..)

/-- Interface for the other output of the classifier. Separate from residual cells. -/
def AllR2BandClosures : Prop := ∀ b : R2Band, b.Closure

/-- Exact sufficiency and necessity for the universal *given* `r=2` cut claim.
No assertion here produces such a cut. -/
theorem r2_given_cut_iff_indexed (done : Finset R2Gap.Index) :
    (∀ (P : Pack) (c : Cut), P.r c = 2 → EFLF3.Colourable15 P.complete) ↔
      AllR2BandClosures ∧ R2Gap.IndexedClosures done ∧ R2Gap.PendingClosures done := by
  constructor
  · intro h
    refine ⟨?_, ?_, ?_⟩
    · intro b P c hb
      exact h P c hb.1
    · intro i _ P c hi _ _
      exact h P c hi.1
    · intro i _ P c hi _ _
      exact h P c hi.1
  · rintro ⟨band, known, pending⟩ P c hr
    rcases P.r2_classify c hr with ⟨b, hb⟩ | ⟨g, hg, hsig, hrows, hshore⟩
    · exact band b P c hb
    · have gaps : ∀ i : R2Gap.Index, (R2Gap.atIndex i).Closure := by
        intro i
        by_cases hmem : i ∈ done
        · exact known i hmem
        · exact pending i hmem
      exact R2Gap.indexed_iff_membership.mp gaps g hg P c hsig hrows hshore

theorem AllR2BandClosures.iff_high_and_h7 : AllR2BandClosures ↔
    (∀ b : R2Band, 8 ≤ b.parameters.h → b.Closure) ∧
      R2Band.h7k0.Closure ∧ R2Band.h7k1.Closure := by
  constructor
  · intro h
    exact ⟨fun b _ => h b, h .h7k0, h .h7k1⟩
  · rintro ⟨high, h0, h1⟩ b
    cases b
    · exact h0
    · exact h1
    all_goals exact high _ (by decide)

/-- The local dispatch still needs a selector for the global claim. -/
theorem Pack.colour_of_exact_two_cut_selector (P : Pack)
    (selector : ∃ c : Cut, P.r c = 2) (done : Finset R2Gap.Index)
    (bands : AllR2BandClosures) (known : R2Gap.IndexedClosures done)
    (pending : R2Gap.PendingClosures done) : EFLF3.Colourable15 P.complete := by
  obtain ⟨c, hc⟩ := selector
  exact (r2_given_cut_iff_indexed done).mpr ⟨bands, known, pending⟩ P c hc

/-- The current 108 slots, independently of any sample or proof status. -/
theorem R2Gap.index_count : R2Gap.all.length = 108 := by decide +kernel

/-- The three disjoint bins exhaust the exact residual list. -/
theorem R2Gap.index_bins :
    (R2Gap.all.filter (fun g => g.h ≤ 6)).length = 81 ∧
    (R2Gap.all.filter (fun g => g.h = 7 ∧ 3 ≤ g.k ∧ g.k ≤ 5)).length = 21 ∧
    (R2Gap.all.filter (fun g => g.h = 7 ∧ g.k = 2)).length = 6 ∧
    ∀ g ∈ R2Gap.all, g.h ≤ 6 ∨ (g.h = 7 ∧ 3 ≤ g.k ∧ g.k ≤ 5) ∨
      (g.h = 7 ∧ g.k = 2) := by
  refine ⟨by decide +kernel, by decide +kernel, by decide +kernel, ?_⟩
  intro g hg
  exact of_decide_eq_true (List.all_eq_true.mp
    (show R2Gap.all.all (fun a => decide (a.h ≤ 6 ∨
      (a.h = 7 ∧ 3 ≤ a.k ∧ a.k ≤ 5) ∨ (a.h = 7 ∧ a.k = 2))) = true by decide +kernel) g hg)

end EFLF3.WeakCut
