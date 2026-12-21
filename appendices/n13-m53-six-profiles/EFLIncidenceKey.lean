import Lean

namespace EFLKey

def Inj (f : A → B) : Prop := ∀ ⦃x y⦄, f x = f y → x = y

def Onto (f : A → B) : Prop := ∀ y, ∃ x, f x = y

structure Enum (A : Type) where
  elements : List A
  nodup : elements.Nodup
  all : ∀ x, x ∈ elements

private theorem Enum.number (E : Enum A) : ∃ f : A → Fin E.elements.length, Inj f ∧ Onto f := by
  have ex (x : A) : ∃ i : Fin E.elements.length, E.elements.get i = x := List.mem_iff_get.mp (E.all x)
  let f (x : A) := Classical.choose (ex x)
  have hf (x : A) : E.elements.get (f x) = x := Classical.choose_spec (ex x)
  refine ⟨f,?_,?_⟩
  · intro x y e
    exact (hf x).symm.trans ((congrArg E.elements.get e).trans (hf y))
  · intro i
    let x := E.elements.get i
    refine ⟨x,Fin.ext ?_⟩
    apply List.getElem?_inj (f x).isLt E.nodup
    have e : E.elements[(f x).val]'(f x).isLt = E.elements[i.val]'i.isLt := hf x
    simp only [List.getElem?_eq, dif_pos (f x).isLt, dif_pos i.isLt, e]

private theorem same_order_bijection (E : Enum A) (F : Enum B)
    (eq : E.elements.length = F.elements.length) : ∃ f : A → B, Inj f ∧ Onto f := by
  obtain ⟨a,ai,ao⟩ := E.number
  obtain ⟨b,bi,bo⟩ := F.number
  have ex (x : A) := bo ((a x).cast eq)
  let f (x : A) := Classical.choose (ex x)
  have hf (x : A) : b (f x) = (a x).cast eq := Classical.choose_spec (ex x)
  refine ⟨f,?_,?_⟩
  · intro x y e
    have hv := (hf x).symm.trans ((congrArg b e).trans (hf y))
    exact ai (Fin.ext (congrArg (fun i : Fin F.elements.length => i.val) hv))
  · intro y
    obtain ⟨x,ha⟩ := ao ((b y).cast eq.symm)
    have he := congrArg (fun i : Fin E.elements.length => i.val) ha
    exact ⟨x,bi ((hf x).trans (Fin.ext he))⟩

private def test [DecidableEq K] (p : A → K) (k : K) (x : A) : Bool := decide (p x=k)

private def fiberMember [DecidableEq K] (E : Enum A) (p : A → K) (k : K)
    (x : {x : A // x ∈ E.elements.filter (test p k)}) : {x : A // p x = k} :=
  ⟨x.val,of_decide_eq_true ((List.mem_filter.mp x.property).2)⟩

/-- The histogram bin is a count of all vertices in its cell, including an
    empty-incidence cell if the label type is a type of incidence masks. -/
def Enum.fiber [DecidableEq K] (E : Enum A) (p : A → K) (k : K) : Enum {x : A // p x = k} where
  elements := (E.elements.filter (test p k)).attach.map (fiberMember E p k)
  nodup := by
    have hm : (((E.elements.filter (test p k)).attach.map (fiberMember E p k)).map Subtype.val) =
        E.elements.filter (test p k) := by
      rw [List.map_map]
      exact List.attach_map_subtype_val _
    have hnd : (((E.elements.filter (test p k)).attach.map (fiberMember E p k)).map Subtype.val).Nodup :=
      hm.symm ▸ List.Nodup.sublist (List.filter_sublist _) E.nodup
    exact List.Pairwise.of_map (R := fun x y : {x : A // p x = k} => x ≠ y)
      (S := fun x y : A => x ≠ y) Subtype.val (fun _ _ h eq => h (congrArg Subtype.val eq)) hnd
  all x := by
    have h : x.val ∈ E.elements.filter (test p k) := List.mem_filter.mpr
      ⟨E.all x.val,decide_eq_true x.property⟩
    exact List.mem_map.mpr ⟨⟨x.val,h⟩,List.mem_attach _ _,Subtype.ext rfl⟩

def histogram [DecidableEq K] (E : Enum A) (label : A → K) (key : K) : Nat :=
  (E.fiber label key).elements.length

/-- Equal histograms give a bijection of points preserving every cell label.
    There is no assumption that any particular cell is populated. -/
theorem histogram_bijection {A B K : Type} [DecidableEq K]
    (E : Enum A) (F : Enum B) (p : A → K) (q : B → K)
    (h : ∀ k, histogram E p k = histogram F q k) :
    ∃ f : A → B, Inj f ∧ Onto f ∧ ∀ x, q (f x) = p x := by
  have ex (k : K) := same_order_bijection (E.fiber p k) (F.fiber q k) (h k)
  let bin (k : K) := Classical.choose (ex k)
  have binI (k : K) : Inj (bin k) := (Classical.choose_spec (ex k)).1
  have binO (k : K) : Onto (bin k) := (Classical.choose_spec (ex k)).2
  let f (x : A) := (bin (p x) ⟨x,rfl⟩).val
  have pf (x : A) : q (f x) = p x := (bin (p x) ⟨x,rfl⟩).property
  have pf' (k : K) (x : {x : A // p x=k}) : f x.val = (bin k x).val := by
    obtain ⟨x,hx⟩ := x
    subst k
    rfl
  refine ⟨f,?_,?_,pf⟩
  · intro x y e
    have hk : p y = p x := (pf y).symm.trans ((congrArg q e).symm.trans (pf x))
    let z : {x' : A // p x'=p x} := ⟨y,hk⟩
    have ee : bin (p x) ⟨x,rfl⟩ = bin (p x) z := Subtype.ext (e.trans (pf' _ z))
    exact congrArg Subtype.val (binI (p x) ee)
  · intro y
    obtain ⟨x,hx⟩ := binO (q y) ⟨y,rfl⟩
    exact ⟨x.val,(pf' _ x).trans (congrArg Subtype.val hx)⟩

private theorem nodup_le_subset [DecidableEq A] {xs ys : List A}
    (nd : xs.Nodup) (sub : xs ⊆ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    have ha := sub (List.mem_cons_self a xs)
    have head := (List.nodup_cons.mp nd).1
    have hb := ih (List.nodup_cons.mp nd).2 (ys:=ys.erase a) (by
      intro x hx
      have ne : x≠a := fun h => head (h ▸ hx)
      exact (List.mem_erase_of_ne ne).mpr (sub (List.mem_cons_of_mem _ hx)))
    have hp := List.length_pos_of_mem ha
    rw [List.length_erase_of_mem ha] at hb
    simp only [List.length_cons]
    omega

private theorem enum_length_le (E : Enum A) (F : Enum B) (f : A → B) (fi : Inj f) :
    E.elements.length ≤ F.elements.length := by
  letI : DecidableEq B := Classical.typeDecidableEq B
  have nd : (E.elements.map f).Nodup := List.Pairwise.map f (fun _ _ h e => h (fi e)) E.nodup
  have hh := nodup_le_subset nd (ys:=F.elements) (fun {x} _ => F.all x)
  rwa [List.length_map] at hh

private theorem enum_length_eq (E : Enum A) (F : Enum B) (f : A → B) (fi : Inj f) (fo : Onto f) :
    E.elements.length = F.elements.length := by
  let g (y : B) := Classical.choose (fo y)
  have fg (y : B) : f (g y) = y := Classical.choose_spec (fo y)
  have gi : Inj g := by
    intro x y h
    exact (fg x).symm.trans ((congrArg f h).trans (fg y))
  exact Nat.le_antisymm (enum_length_le E F f fi) (enum_length_le F E g gi)

/-- The converse of the histogram theorem: a label-preserving bijection
    gives exactly the same cardinality in every indexed bin. -/
theorem histogram_invariant {A B K : Type} [DecidableEq K]
    (E : Enum A) (F : Enum B) (p : A → K) (q : B → K) (f : A → B)
    (fi : Inj f) (fo : Onto f) (hf : ∀ x, q (f x) = p x) :
    ∀ k, histogram E p k = histogram F q k := by
  intro k
  let localF (x : {x : A // p x=k}) : {y : B // q y=k} := ⟨f x.val,(hf x.val).trans x.property⟩
  have localI : Inj localF := by
    intro x y h
    exact Subtype.ext (fi (congrArg Subtype.val h))
  have localO : Onto localF := by
    intro y
    obtain ⟨x,hx⟩ := fo y.val
    have pEq : p x = k := (hf x).symm.trans ((congrArg q hx).trans y.property)
    exact ⟨⟨x,pEq⟩,Subtype.ext hx⟩
  exact enum_length_eq (E.fiber p k) (F.fiber q k) localF localI localO

theorem histogram_iff {A B K : Type} [DecidableEq K]
    (E : Enum A) (F : Enum B) (p : A → K) (q : B → K) :
    (∀ k, histogram E p k = histogram F q k) ↔
    ∃ f : A → B, Inj f ∧ Onto f ∧ ∀ x, q (f x) = p x := by
  constructor
  · exact histogram_bijection E F p q
  · rintro ⟨f,fi,fo,hf⟩
    exact histogram_invariant E F p q f fi fo hf

/-- Pair completion is forced: a distinct pair is a short line iff no long
    line contains both points. -/
def IsShort (inc : A → I → Prop) (x y : A) : Prop :=
  x ≠ y ∧ ¬ ∃ i, inc x i ∧ inc y i

/-- A point bijection and a relabelling onto the target long-line labels that
    preserve long-line incidence preserve all the forced two-point lines. -/
theorem forced_pairs_invariant {A B I J : Type} (f : A → B) (r : I → J)
    (fi : Inj f) (ro : Onto r) (inc : A → I → Prop) (inc' : B → J → Prop)
    (correspond : ∀ x i, inc x i ↔ inc' (f x) (r i)) (x y : A) :
    IsShort inc x y ↔ IsShort inc' (f x) (f y) := by
  constructor
  · rintro ⟨ne,no⟩
    refine ⟨fun h => ne (fi h),?_⟩
    rintro ⟨j,hx,hy⟩
    obtain ⟨i,rfl⟩ := ro j
    exact no ⟨i,(correspond x i).mpr hx,(correspond y i).mpr hy⟩
  · rintro ⟨ne,no⟩
    refine ⟨fun h => ne (congrArg f h),?_⟩
    rintro ⟨i,hx,hy⟩
    exact no ⟨r i,(correspond x i).mp hx,(correspond y i).mp hy⟩

/-- After the line lists are aligned by a size-preserving permutation,
    equality of incidence histograms exactly characterizes full isomorphism
    with those line indices: long incidences and the forced short lines.
    `Mask` may be any label type with test bits that jointly recover labels. -/
theorem full_incidence_iff {A B K I : Type} [DecidableEq K]
    (E : Enum A) (F : Enum B) (p : A → K) (q : B → K) (read : K → I → Bool)
    (faithful : ∀ a b, (∀ i, read a i = read b i) → a=b) :
    (∀ k, histogram E p k = histogram F q k) ↔
    ∃ f : A → B, Inj f ∧ Onto f ∧
      (∀ x i, read (p x) i = read (q (f x)) i) ∧
      ∀ x y, IsShort (fun z i => read (p z) i = true) x y ↔
        IsShort (fun z i => read (q z) i = true) (f x) (f y) := by
  constructor
  · intro h
    obtain ⟨f,fi,fo,hf⟩ := (histogram_iff E F p q).mp h
    have br (x : A) (i : I) : read (p x) i = read (q (f x)) i :=
      congrArg (fun a => read a i) (hf x).symm
    refine ⟨f,fi,fo,br,?_⟩
    intro x y
    apply forced_pairs_invariant f (fun i : I => i) fi (fun i => ⟨i,rfl⟩) _ _ _ x y
    intro z i
    rw [br]
  · rintro ⟨f,fi,fo,br,_⟩
    exact (histogram_iff E F p q).mpr ⟨f,fi,fo,fun x => (faithful _ _ (br x)).symm⟩

#print axioms histogram_iff
#print axioms full_incidence_iff
#print axioms histogram_bijection
#print axioms forced_pairs_invariant

end EFLKey
