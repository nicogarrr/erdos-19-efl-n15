module
public import EFLF3.WeakCut.PureM79FromCertificates

@[expose] public section

namespace EFLF3.WeakCut

set_option maxRecDepth 20000
set_option maxHeartbeats 10000000

private def lutColour (table : List (Triple × Fin 15)) (L : Triple) : Fin 15 :=
  ((table.find? fun e => decide (e.1 = L)).map Prod.snd).getD 0

private theorem colourable_of_occupancy (S : EFLF3.LinearSpace) (f : Triple → Fin 15)
    (h : ∀ v : Point, ∀ k : Fin 15, (S.lines.filter fun L => v ∈ L ∧ f L = k).card ≤ 1) :
    EFLF3.Colourable15 S := by
  refine ⟨f, ?_⟩
  intro L M hL hM hne hi heq
  obtain ⟨v, hv⟩ := hi
  have hvL := (Finset.mem_inter.mp hv).1
  have hvM := (Finset.mem_inter.mp hv).2
  have hsub : ({L,M} : Finset Triple) ⊆ S.lines.filter (fun N => v ∈ N ∧ f N = f L) := by
    intro N hN
    rcases Finset.mem_insert.mp hN with rfl | hm
    · exact Finset.mem_filter.mpr ⟨hL, hvL, rfl⟩
    · rw [Finset.mem_singleton.mp hm]
      exact Finset.mem_filter.mpr ⟨hM, hvM, heq.symm⟩
  have hc := Finset.card_le_card hsub
  rw [Finset.card_pair hne] at hc
  have hbound := h v (f L)
  omega

def pendantTriples : Finset Triple :=
  {{0, 1, 2}, {0, 3, 4}, {0, 5, 6}, {0, 7, 8}, {0, 9, 10}, {3, 5, 7}, {3, 6, 9}, {3, 8, 10}, {4, 5, 10}, {4, 6, 8}, {4, 7, 9}, {5, 8, 9}, {6, 7, 10}}
def pendantPack : Pack where
  triples := pendantTriples
  card_triples := by decide
  card_each := by decide
  linear := by decide

private def pendantTable : List (Triple × Fin 15) := [
  ({0, 1, 2}, 5),
  ({0, 3, 4}, 0),
  ({0, 5, 6}, 1),
  ({0, 7, 8}, 2),
  ({0, 9, 10}, 3),
  ({0, 11}, 8),
  ({0, 12}, 9),
  ({0, 13}, 10),
  ({0, 14}, 11),
  ({1, 3}, 7),
  ({1, 4}, 8),
  ({1, 5}, 9),
  ({1, 6}, 10),
  ({1, 7}, 11),
  ({1, 8}, 12),
  ({1, 9}, 13),
  ({1, 10}, 14),
  ({1, 11}, 1),
  ({1, 12}, 4),
  ({1, 13}, 2),
  ({1, 14}, 0),
  ({2, 3}, 8),
  ({2, 4}, 9),
  ({2, 5}, 10),
  ({2, 6}, 11),
  ({2, 7}, 12),
  ({2, 8}, 13),
  ({2, 9}, 14),
  ({2, 10}, 6),
  ({2, 11}, 4),
  ({2, 12}, 2),
  ({2, 13}, 0),
  ({2, 14}, 1),
  ({3, 5, 7}, 3),
  ({3, 6, 9}, 2),
  ({3, 8, 10}, 1),
  ({3, 11}, 9),
  ({3, 12}, 10),
  ({3, 13}, 11),
  ({3, 14}, 12),
  ({4, 5, 10}, 2),
  ({4, 6, 8}, 3),
  ({4, 7, 9}, 1),
  ({4, 11}, 10),
  ({4, 12}, 11),
  ({4, 13}, 12),
  ({4, 14}, 13),
  ({5, 8, 9}, 0),
  ({5, 11}, 11),
  ({5, 12}, 12),
  ({5, 13}, 13),
  ({5, 14}, 14),
  ({6, 7, 10}, 0),
  ({6, 11}, 12),
  ({6, 12}, 13),
  ({6, 13}, 14),
  ({6, 14}, 6),
  ({7, 11}, 13),
  ({7, 12}, 14),
  ({7, 13}, 6),
  ({7, 14}, 7),
  ({8, 11}, 14),
  ({8, 12}, 6),
  ({8, 13}, 7),
  ({8, 14}, 8),
  ({9, 11}, 6),
  ({9, 12}, 7),
  ({9, 13}, 8),
  ({9, 14}, 9),
  ({10, 11}, 7),
  ({10, 12}, 8),
  ({10, 13}, 9),
  ({10, 14}, 10),
  ({11, 12}, 0),
  ({11, 13}, 3),
  ({11, 14}, 2),
  ({12, 13}, 1),
  ({12, 14}, 3),
  ({13, 14}, 4)
]

theorem pendantPack_colourable : EFLF3.Colourable15 pendantPack.complete := by
  apply colourable_of_occupancy _ (lutColour pendantTable)
  decide

def disjointTriples : Finset Triple :=
  {{0, 3, 4}, {0, 5, 6}, {0, 7, 8}, {0, 9, 10}, {1, 2, 11}, {3, 5, 7}, {3, 6, 9}, {3, 8, 10}, {4, 5, 10}, {4, 6, 8}, {4, 7, 9}, {5, 8, 9}, {6, 7, 10}}
def disjointPack : Pack where
  triples := disjointTriples
  card_triples := by decide
  card_each := by decide
  linear := by decide

private def disjointTable : List (Triple × Fin 15) := [
  ({0, 1}, 6),
  ({0, 2}, 7),
  ({0, 3, 4}, 0),
  ({0, 5, 6}, 1),
  ({0, 7, 8}, 2),
  ({0, 9, 10}, 3),
  ({0, 11}, 8),
  ({0, 12}, 9),
  ({0, 13}, 10),
  ({0, 14}, 11),
  ({1, 2, 11}, 5),
  ({1, 3}, 7),
  ({1, 4}, 8),
  ({1, 5}, 9),
  ({1, 6}, 10),
  ({1, 7}, 11),
  ({1, 8}, 12),
  ({1, 9}, 13),
  ({1, 10}, 14),
  ({1, 12}, 4),
  ({1, 13}, 2),
  ({1, 14}, 0),
  ({2, 3}, 8),
  ({2, 4}, 9),
  ({2, 5}, 10),
  ({2, 6}, 11),
  ({2, 7}, 12),
  ({2, 8}, 13),
  ({2, 9}, 14),
  ({2, 10}, 6),
  ({2, 12}, 2),
  ({2, 13}, 0),
  ({2, 14}, 1),
  ({3, 5, 7}, 3),
  ({3, 6, 9}, 2),
  ({3, 8, 10}, 1),
  ({3, 11}, 9),
  ({3, 12}, 10),
  ({3, 13}, 11),
  ({3, 14}, 12),
  ({4, 5, 10}, 2),
  ({4, 6, 8}, 3),
  ({4, 7, 9}, 1),
  ({4, 11}, 10),
  ({4, 12}, 11),
  ({4, 13}, 12),
  ({4, 14}, 13),
  ({5, 8, 9}, 0),
  ({5, 11}, 11),
  ({5, 12}, 12),
  ({5, 13}, 13),
  ({5, 14}, 14),
  ({6, 7, 10}, 0),
  ({6, 11}, 12),
  ({6, 12}, 13),
  ({6, 13}, 14),
  ({6, 14}, 6),
  ({7, 11}, 13),
  ({7, 12}, 14),
  ({7, 13}, 6),
  ({7, 14}, 7),
  ({8, 11}, 14),
  ({8, 12}, 6),
  ({8, 13}, 7),
  ({8, 14}, 8),
  ({9, 11}, 6),
  ({9, 12}, 7),
  ({9, 13}, 8),
  ({9, 14}, 9),
  ({10, 11}, 7),
  ({10, 12}, 8),
  ({10, 13}, 9),
  ({10, 14}, 10),
  ({11, 12}, 0),
  ({11, 13}, 3),
  ({11, 14}, 2),
  ({12, 13}, 1),
  ({12, 14}, 3),
  ({13, 14}, 4)
]

theorem disjointPack_colourable : EFLF3.Colourable15 disjointPack.complete := by
  apply colourable_of_occupancy _ (lutColour disjointTable)
  decide

end EFLF3.WeakCut
