module

public import EFLF3.WeakCut.STS9Rescue
public import EFLF3.OneQuintetAssembly

@[expose] public section

namespace EFLF3

/-- Independent proof inputs for the two registered worlds. Neither world
    supplies a missing coverage proof for the other or for other spaces. -/
structure AssemblyClosures : Prop where
  pure79 : WeakCut.LocalClosures
  f1twoComplete : OneQuintet.F1Closures

theorem colour_in_two_worlds (h : AssemblyClosures) :
    (∀ P : WeakCut.Pack, ∃ c : WeakCut.Cut, P.r c ≤ 2 ∧ Colourable15 P.complete) ∧
    (∀ S : LinearSpace, OneQuintet.TwoCompleteDomain S → Colourable15 S) :=
  ⟨fun P => P.exists_weak_cut_and_colour h.pure79,
    fun S hs => OneQuintet.colour_of_twoComplete S hs h.f1twoComplete⟩

end EFLF3
