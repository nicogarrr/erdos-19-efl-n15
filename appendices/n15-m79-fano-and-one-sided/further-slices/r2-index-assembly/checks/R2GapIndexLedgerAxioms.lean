module

public import EFLF3.WeakCut.R2GapIndexLedger

open EFLF3 EFLF3.WeakCut

#check R2Gap.IndexedClosures.insert
#check R2Gap.IndexedClosures.union
#check r2_given_cut_iff_indexed
#check AllR2BandClosures.iff_high_and_h7
#check Pack.colour_of_exact_two_cut_selector
#print axioms R2Gap.IndexedClosures.insert
#print axioms R2Gap.IndexedClosures.union
#print axioms r2_given_cut_iff_indexed
#print axioms AllR2BandClosures.iff_high_and_h7
#print axioms Pack.colour_of_exact_two_cut_selector
#print axioms R2Gap.index_count
#print axioms R2Gap.index_bins

private def slotOne : R2Gap.Index := ⟨1, by decide +kernel⟩

/-- Interface regression. This is not a proof of the W-common slot. -/
example (closure : R2Gap.all[1].Closure) : R2Gap.IndexedClosures {slotOne} := by
  exact R2Gap.IndexedClosures.empty.insert slotOne closure

example : (R2Gap.atIndex slotOne).h = 0 ∧ (R2Gap.atIndex slotOne).k = 0 ∧
    (R2Gap.atIndex slotOne).rows = [0, 0, 0, 0, 0, 0, 0] ∧
    (R2Gap.atIndex slotOne).shore = .wCommon := by decide +kernel
