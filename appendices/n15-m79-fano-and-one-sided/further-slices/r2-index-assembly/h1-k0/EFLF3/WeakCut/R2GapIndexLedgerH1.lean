import EFLF3.WeakCut.R2GapIndexLedger
import EFLF3.WeakCut.H1GapFinal

namespace EFLF3.WeakCut

/-- Only the three full slots discharged by the separately audited H1 package. -/
private def h1A : R2Gap.Index := ⟨3, by decide +kernel⟩
private def h1W : R2Gap.Index := ⟨4, by decide +kernel⟩
private def h1D : R2Gap.Index := ⟨5, by decide +kernel⟩

def R2Gap.h1ImportedSlots : Finset R2Gap.Index := {h1A, h1W, h1D}

theorem R2Gap.h1ImportedSlots_closed : R2Gap.IndexedClosures R2Gap.h1ImportedSlots := by
  intro i hi
  simp [R2Gap.h1ImportedSlots] at hi
  rcases hi with rfl | rfl | rfl
  · exact R2GapPilotPack.h1_aCommon_closure
  · exact R2GapPilotPack.h1_wCommon_closure
  · exact R2GapPilotPack.h1_disjoint_closure

/-- Still conditional: the imported H1 proofs remove just three slots. -/
theorem Pack.colour_of_given_r2_cut_with_h1 (P : Pack) (c : Cut) (hr : P.r c = 2)
    (bands : AllR2BandClosures) (pending : R2Gap.PendingClosures R2Gap.h1ImportedSlots) :
    EFLF3.Colourable15 P.complete :=
  (r2_given_cut_iff_indexed _).mpr ⟨bands, R2Gap.h1ImportedSlots_closed, pending⟩ P c hr

end EFLF3.WeakCut
