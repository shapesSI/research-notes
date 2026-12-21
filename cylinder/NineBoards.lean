/-
  The width-nine cylindrical board. Lean 4.24.0, Std only.

  A mask encodes one row. Column j is occupied iff bit j is set.
  The outer list of predecessor sets is in ascending order of the last
  row mask. In particular, preserving a vector preserves all 512 entries.

  Trust boundary: only "certificate" uses native_decide. See the axiom
  reports at the end. No empirical assumption about future rows is used.
-/
import Std

namespace Nine

def masks : List Nat := List.range 512

-- Check each occupied column j against j + 1 and j - 1 on the next row.
-- Adding 8 before reducing modulo 9 avoids truncated natural subtraction.
def compatible (a b : Nat) : Bool :=
  (List.range 9).all fun j =>
    !(a.testBit j && (b.testBit ((j + 1) % 9) || b.testBit ((j + 8) % 9)))

def predecessors : List (List Nat) :=
  masks.map fun b => masks.filter (fun a => compatible a b)

def readAt (v : Array Nat) (a : Nat) : Nat := v[a]?.getD 0

-- Each compatible predecessor contributes its full number of histories.
def step (v : List Nat) : List Nat :=
  let t := v.toArray
  predecessors.map fun p => (p.map (readAt t)).sum

-- F h is the exact vector of counts by final row at height h.
-- One artificial empty row at height zero allows every first row.
def F : Nat → List Nat
  | 0 => masks.map (fun a => if a = 0 then 1 else 0)
  | h + 1 => step (F h)

theorem length_F (h : Nat) : (F h).length = 512 := by
  cases h <;> simp only [F, step, predecessors, masks, List.length_map, List.length_range]

def C (h : Nat) : Nat := (F h).sum

def residues (v : List Nat) : List Nat := v.map (· % 64)

theorem sum_residues (v : List Nat) :
    (residues v).sum % 64 = v.sum % 64 := by
  unfold residues
  induction v with
  | nil => rfl
  | cons a t ih =>
    simp only [List.map_cons, List.sum_cons]
    omega

theorem read_residues (v : List Nat) (a : Nat) :
    (readAt v.toArray a) % 64 = readAt (residues v).toArray a := by
  simp only [readAt, residues, List.getElem?_toArray, List.getElem?_map]
  cases v[a]? <;> rfl

theorem read_subset (v p : List Nat) :
    residues (p.map (readAt v.toArray)) =
      p.map (readAt (residues v).toArray) := by
  change (p.map (readAt v.toArray)).map (· % 64) = _
  rw [List.map_map]
  apply congrArg (fun f : Nat → Nat => p.map f)
  funext a
  exact read_residues v a

theorem sum_congruent {v w : List Nat} (e : residues v = residues w) :
    v.sum % 64 = w.sum % 64 := by
  rw [← sum_residues v, ← sum_residues w, e]

theorem step_congruent {v w : List Nat} (e : residues v = residues w) :
    residues (step v) = residues (step w) := by
  simp only [residues, step, List.map_map]
  apply congrArg (fun f : List Nat → Nat => predecessors.map f)
  funext p
  apply sum_congruent
  rw [read_subset, read_subset, e]

-- Finite check, using exact natural numbers up to height 24.
theorem certificate :
    C 15 % 64 = 0 ∧
    (∀ j : Fin 8, C (16 + j.val) % 64 = 32) ∧
    residues (F 22) = residues (F 24) := by
  native_decide

theorem cycle (k : Nat) :
    residues (F (22 + k)) = residues (F (24 + k)) := by
  induction k with
  | zero => exact certificate.2.2
  | succ k ih =>
    rw [Nat.add_succ, Nat.add_succ, F, F]
    exact step_congruent ih

theorem plateau (h : Nat) (hh : 16 ≤ h) : C h % 64 = 32 := by
  induction h using Nat.strongRecOn with
  | ind h ih =>
    by_cases b : h < 24
    · let j : Fin 8 := ⟨h - 16, by omega⟩
      have eh : h = 16 + j.val := by dsimp [j]; omega
      rw [eh]
      exact certificate.2.1 j
    · obtain ⟨k, rfl⟩ : ∃ k, h = 24 + k := ⟨h - 24, by omega⟩
      have eq : C (22 + k) % 64 = C (24 + k) % 64 :=
        sum_congruent (cycle k)
      rw [← eq]
      exact ih (22 + k) (by omega) (by omega)

theorem five_halvings (h : Nat) (hh : 16 ≤ h) :
    32 ∣ C h ∧ ¬ 64 ∣ C h := by
  have e := plateau h hh
  omega

theorem sharp : 64 ∣ C 15 := Nat.dvd_of_mod_eq_zero certificate.1

#print axioms step_congruent
#print axioms certificate
#print axioms plateau
#print axioms five_halvings
#print axioms sharp

end Nine

/-
  From legal placements to the recurrence. Each board is an ordered list
  of row masks, with the newest row first. Rows are labeled, so no rotation
  or reflection is identified. The enumeration below is a specification,
  never materialized by the numerical certificate.
-/
namespace Nine

def fits (b : Nat) : List Nat → Prop
  | [] => True
  | a :: _ => compatible a b = true

def legal : List Nat → Prop
  | [] => True
  | b :: xs => b < 512 ∧ fits b xs ∧ legal xs

-- The empty predecessor used by the recurrence imposes no restriction.
theorem fits_iff (b : Nat) (xs : List Nat) :
    fits b xs ↔ compatible (xs.headD 0) b = true := by
  cases xs with
  | nil => simp [fits, compatible]
  | cons a xs => rfl

theorem legal_head {xs : List Nat} (v : legal xs) : xs.headD 0 ∈ masks := by
  apply List.mem_range.mpr
  cases xs with
  | nil => exact Nat.zero_lt_succ 511
  | cons a xs => exact v.1

-- The bucket for final row b contains all possible histories ending in b.
-- At height zero there is one history and its artificial endpoint is zero.
def bucket : Nat → Nat → List (List Nat)
  | 0, b => if b = 0 then [[]] else []
  | h+1, b =>
    ((masks.filter (fun a => compatible a b)).flatMap (bucket h)).map (b :: ·)

def boards (h : Nat) : List (List Nat) := masks.flatMap (bucket h)

theorem mem_bucket (h b : Nat) (hb : b ∈ masks) (xs : List Nat) :
    xs ∈ bucket h b ↔ xs.length = h ∧ xs.headD 0 = b ∧ legal xs := by
  induction h generalizing b xs with
  | zero =>
    cases xs <;> by_cases e : b = 0 <;> simp [bucket, legal, e, eq_comm]
  | succ h ih =>
    cases xs with
    | nil => simp [bucket]
    | cons x xs =>
      rw [bucket, List.mem_map]
      constructor
      · rintro ⟨t, ht, ht'⟩
        obtain ⟨hbx, htx⟩ := List.cons.inj ht'
        subst x
        subst t
        obtain ⟨a, ha, hxs⟩ := List.mem_flatMap.mp ht
        obtain ⟨hma, hcomp⟩ := List.mem_filter.mp ha
        obtain ⟨hlen, hhead, hlegal⟩ := (ih a hma xs).mp hxs
        refine ⟨congrArg Nat.succ hlen, rfl, List.mem_range.mp hb,
          (fits_iff b xs).mpr ?_, hlegal⟩
        rw [hhead]
        exact hcomp
      · rintro ⟨hlen, hhead, v⟩
        change x = b at hhead
        subst x
        have hmask := legal_head v.2.2
        refine ⟨xs, List.mem_flatMap.mpr ⟨xs.headD 0, ?_, ?_⟩, rfl⟩
        · exact List.mem_filter.mpr ⟨hmask, (fits_iff b xs).mp v.2.1⟩
        · exact (ih _ hmask xs).mpr ⟨Nat.succ.inj hlen, rfl, v.2.2⟩

-- Exact coverage of the geometric specification.
theorem mem_boards (h : Nat) (xs : List Nat) :
    xs ∈ boards h ↔ xs.length = h ∧ legal xs := by
  rw [boards, List.mem_flatMap]
  constructor
  · rintro ⟨b, hb, hx⟩
    obtain ⟨len, _, ok⟩ := (mem_bucket h b hb xs).mp hx
    exact ⟨len, ok⟩
  · rintro ⟨len, ok⟩
    have hb := legal_head ok
    exact ⟨_, hb, (mem_bucket h _ hb xs).mpr ⟨len, rfl, ok⟩⟩

-- Distinct mask buckets cannot overlap, because the last row is unique.
theorem join_nodup (h : Nat) (p : List Nat) (hn : p.Nodup)
    (hp : ∀ b ∈ p, b ∈ masks) (ih : ∀ b, (bucket h b).Nodup) :
    (p.flatMap (bucket h)).Nodup := by
  rw [List.nodup_iff_pairwise_ne, List.pairwise_flatMap]
  refine ⟨fun b _ => ih b, List.Pairwise.imp_of_mem ?_ hn⟩
  intro a b ha hb hab xs hxs ys hys e
  subst ys
  have hx := ((mem_bucket h a (hp a ha) xs).mp hxs).2.1
  have hy := ((mem_bucket h b (hp b hb) xs).mp hys).2.1
  exact hab (hx.symm.trans hy)

theorem bucket_nodup (h b : Nat) : (bucket h b).Nodup := by
  induction h generalizing b with
  | zero => by_cases e : b = 0 <;> simp [bucket, e]
  | succ h ih =>
    rw [bucket, List.nodup_iff_pairwise_ne, List.pairwise_map]
    have hn : masks.Nodup := List.nodup_range
    have hp : (masks.filter (fun a => compatible a b)).Nodup :=
      List.Pairwise.filter _ hn
    have jt := join_nodup h _ hp (fun _ hm => (List.mem_filter.mp hm).1) ih
    exact List.Pairwise.imp (fun neq eq => neq (List.cons.inj eq).2) jt

theorem boards_nodup (h : Nat) : (boards h).Nodup :=
  join_nodup h masks List.nodup_range (fun _ e => e) (bucket_nodup h)

-- Prove every computed entry counts the corresponding bucket. The only
-- array reads in the recurrence are at indices inside the range.
theorem counts_buckets (h : Nat) :
    F h = masks.map (fun b => (bucket h b).length) := by
  induction h with
  | zero =>
    rw [F]
    apply List.map_congr_left
    intro b _
    by_cases hb : b = 0 <;> simp [bucket, hb]
  | succ h ih =>
    rw [F, step, predecessors, List.map_map]
    apply List.map_congr_left
    intro b _
    simp only [Function.comp_apply, bucket, List.length_map, List.length_flatMap]
    apply congrArg List.sum
    apply List.map_congr_left
    intro a ha
    have ha' : a < 512 := List.mem_range.mp (List.mem_filter.mp ha).1
    rw [ih]
    simp only [readAt, List.getElem?_toArray, List.getElem?_map, masks,
      List.getElem?_range ha']
    rfl

theorem length_boards (h : Nat) : (boards h).length = C h := by
  rw [boards, List.length_flatMap, C, counts_buckets]

theorem board_five_halvings (h : Nat) (hh : 16 ≤ h) :
    32 ∣ (boards h).length ∧ ¬ 64 ∣ (boards h).length := by
  rw [length_boards]
  exact five_halvings h hh

theorem board_sharp : 64 ∣ (boards 15).length := by
  rw [length_boards]
  exact sharp

#print axioms mem_boards
#print axioms boards_nodup
#print axioms length_boards
#print axioms board_five_halvings
#print axioms board_sharp

end Nine
