module

public import EFLF3.WeakCut.Model

public section

namespace EFLF3.WeakCut

private def exampleTriples : Finset Triple :=
  (Finset.range 13).image (fun i => {Fin.ofNat 15 i, Fin.ofNat 15 (i + 1), Fin.ofNat 15 (i + 3)})

private def sample : Pack where
  triples := exampleTriples
  card_triples := by decide +kernel
  card_each := by decide +kernel
  linear := by decide +kernel

private def prefixCut : Cut where
  A := {0, 1, 2, 3, 4, 5, 6}
  card_A := by decide +kernel

example : prefixCut.W.card = 8 := by decide +kernel
example : prefixCut.IsAAW {4, 5, 7} := by decide +kernel
example : ¬ prefixCut.IsAAW {5, 7, 8} := by decide +kernel
example : sample.aawCount prefixCut = 2 := by decide +kernel
example : sample.z = 0 := by decide +kernel
example : sample.d = 3 := by decide +kernel

end EFLF3.WeakCut
