module

public import EFLF3.Model
public import Mathlib.Data.Multiset.Sort

@[expose] public section

namespace EFLF3.OneQuintet

/-- The one-quintet world on fifteen points. The over-all line set is the
    given `LinearSpace`, including all pure exterior long lines. -/
structure Anchor (S : LinearSpace) where
  Q : Line
  mem_lines : Q ∈ S.lines
  card_Q : Q.card = 5
  other_card_le_four : ∀ L ∈ S.lines, L ≠ Q → L.card ≤ 4

theorem Anchor.unique_quintet {S : LinearSpace} (a : Anchor S) (L : Line)
    (hL : L ∈ S.lines) (hcard : L.card = 5) : L = a.Q := by
  by_contra hne
  have := a.other_card_le_four L hL hne
  omega

/-- Number of other long lines at one anchor point. A line through that point
    other than Q cannot touch a second Q point, by pair uniqueness. -/
def Anchor.row {S : LinearSpace} (a : Anchor S) (x : Point) : ℕ :=
  (S.lines.filter fun L => L ≠ a.Q ∧ 3 ≤ L.card ∧ x ∈ L).card

def Anchor.profile {S : LinearSpace} (a : Anchor S) : Multiset ℕ :=
  a.Q.val.map a.row

/-- Two complete rows, all five rows heavy. No singleton, empty row, or
    third complete row occurs in any constructor. -/
inductive F1Profile where
  | p55444 | p55443 | p55442 | p55433 | p55432 | p55422
  | p55333 | p55332 | p55322 | p55222
  deriving DecidableEq, Repr

def F1Profile.all : List F1Profile :=
  [.p55444,.p55443,.p55442,.p55433,.p55432,.p55422,.p55333,.p55332,.p55322,.p55222]

def F1Profile.rows : F1Profile → List ℕ
  | .p55444 => [5,5,4,4,4]
  | .p55443 => [5,5,4,4,3]
  | .p55442 => [5,5,4,4,2]
  | .p55433 => [5,5,4,3,3]
  | .p55432 => [5,5,4,3,2]
  | .p55422 => [5,5,4,2,2]
  | .p55333 => [5,5,3,3,3]
  | .p55332 => [5,5,3,3,2]
  | .p55322 => [5,5,3,2,2]
  | .p55222 => [5,5,2,2,2]

def F1Profile.Applies (b : F1Profile) (S : LinearSpace) : Prop :=
  ∃ a : Anchor S, a.profile = (b.rows : Multiset ℕ)

def F1Profile.Closure (b : F1Profile) : Prop :=
  ∀ S, b.Applies S → Colourable15 S

structure F1Closures : Prop where
  localProof : ∀ b, F1Profile.Closure b

/-- Canonical form for the exact 5,5,x,y,z family. -/
def TwoCompleteDomain (S : LinearSpace) : Prop :=
  ∃ (a : Anchor S) (x y z : ℕ), 2 ≤ z ∧ z ≤ y ∧ y ≤ x ∧ x ≤ 4 ∧
    a.profile = ([5,5,x,y,z] : Multiset ℕ)

private theorem find_profile (x y z : ℕ) (hz : 2 ≤ z) (hzy : z ≤ y)
    (hyx : y ≤ x) (hx : x ≤ 4) : ∃ b : F1Profile, b.rows = [5,5,x,y,z] := by
  have dx : x = 2 ∨ x = 3 ∨ x = 4 := by omega
  have dy : y = 2 ∨ y = 3 ∨ y = 4 := by omega
  have dz : z = 2 ∨ z = 3 ∨ z = 4 := by omega
  rcases dx with rfl | rfl | rfl <;> rcases dy with rfl | rfl | rfl <;>
      rcases dz with rfl | rfl | rfl <;> try omega
  · exact ⟨.p55222, rfl⟩
  · exact ⟨.p55322, rfl⟩
  · exact ⟨.p55332, rfl⟩
  · exact ⟨.p55333, rfl⟩
  · exact ⟨.p55422, rfl⟩
  · exact ⟨.p55432, rfl⟩
  · exact ⟨.p55433, rfl⟩
  · exact ⟨.p55442, rfl⟩
  · exact ⟨.p55443, rfl⟩
  · exact ⟨.p55444, rfl⟩

theorem twoComplete_classify (S : LinearSpace) (h : TwoCompleteDomain S) :
    ∃ b : F1Profile, b.Applies S := by
  obtain ⟨a,x,y,z,hz,hzy,hyx,hx,hrows⟩ := h
  obtain ⟨b,hb⟩ := find_profile x y z hz hzy hyx hx
  exact ⟨b,a,by rw [hb]; exact hrows⟩

theorem colour_of_twoComplete (S : LinearSpace) (h : TwoCompleteDomain S)
    (closures : F1Closures) : Colourable15 S := by
  obtain ⟨b,hb⟩ := twoComplete_classify S h
  exact closures.localProof b S hb

end EFLF3.OneQuintet
