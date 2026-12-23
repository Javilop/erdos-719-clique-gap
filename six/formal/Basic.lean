/- Integer parts of "Triple covers at clique gap six".
   The hypotheses in each statement are supplied in the written argument. -/
namespace GapSix

/- A positive degree in the link graph is at least five in the pair graph.
   Here x is that pair-graph degree, g the number of edges in its graph link. -/
theorem chords (x g p : Nat) (hx : 5 ≤ x) (hg : x ≤ g)
    (h10 : p = 10 → 3*x ≤ 2*g)
    (h11 : p ≤ 11 → x ≤ 11 → 2*x ≤ g)
    (h12 : p ≤ 12 → x ≤ 11 → 2*x ≤ g+2)
    (h12a : p = 10 → x = 12 → 24 ≤ g)
    (h12b : p ≤ 12 → x = 12 → 21 ≤ g) :
    (p = 10 → 11*x+35 ≤ 9*g) ∧ (p = 11 → 3*x+65 ≤ 8*g) ∧
    (p = 12 → 5*x+39 ≤ 8*g) := by
  by_cases hk : x=13 <;> omega

/- Each vertex link uses a active neighbours, e pairs and l triples.
   The small graph table is an external input. -/
theorem link_charge (p t l a e : Nat) (pa : 10 ≤ p) (pt : 2*p+1 ≤ t)
    (aa : 11 ≤ a) (a12 : a ≤ 12 → 68 ≤ l)
    (a13 : a = 13 → p ≤ 12 → 64 ≤ l) (a13' : a = 13 → 53 ≤ l)
    (edges : 14 ≤ a → 2*t+5 ≤ e) (sumG : 2*e ≤ 3*l)
    (e10 : 14 ≤ a → p = 10 → 22*e+35*a ≤ 27*l)
    (e11 : 14 ≤ a → p = 11 → 6*e+65*a ≤ 24*l)
    (e12 : 14 ≤ a → p = 12 → 10*e+39*a ≤ 24*l) :
    (a ≤ 12 → 68 ≤ l) ∧ (a ≤ 13 → 106 ≤ l + 2*t) ∧ 120 ≤ l + 3*t := by
  omega

/- The contribution of a single reachable support. -/
theorem local_charge (k j D A : Nat)
    (k0 : k = 0 → 8 ≤ j) (k1 : k = 1 → 5 ≤ j)
    (k2 : k = 2 → (2 ≤ j ∧ 1 ≤ D ∧ (j = 2 → 2 ≤ D)))
    (k3 : k = 3 → (1 ≤ j ∧ 3 ≤ D ∧ (j = 1 → 4 ≤ D ∧ 10 ≤ 2*D+A)))
    (k4 : 4 ≤ k → 6 ≤ D)
    (high : 4 ≤ k → j = 0 → 24 ≤ 2*D+A) :
    6 ≤ 2*j+D ∧ 24 ≤ 2*D+A+14*j := by
  omega

/- s is the number of stars, p the number of centres, u the number
   of reachable full supports. For s=6,7,8 the last three bounds
   use 12*C(s,2) plus the high occurrence charge. -/
def Ledger (s p q u : Nat) : Prop :=
  s + p ≤ 8 ∧ q + 3*s + 3*p ≤ 34+u ∧
  (s = 0 → 3*u ≤ 10*p) ∧ (s = 1 → 5*u ≤ 10*p) ∧
  (s = 2 → 6*u ≤ 20*p+6) ∧ (s = 3 → 6*u ≤ 20*p+18) ∧
  (s = 4 → 6*u ≤ 20*p+36) ∧ (s = 5 → 6*u ≤ 20*p+60) ∧
  (s = 6 → 6*u ≤ 20*p+90 ∧ 24*u ≤ 252+140*p) ∧
  (s = 7 → 24*u ≤ 336+140*p) ∧ (s = 8 → 24*u ≤ 456+140*p)

set_option maxHeartbeats 600000 in
theorem ranges (s p q u : Nat) (H : Ledger s p q u) :
    (s=0 ∧ q≤36 ∧ (q=36 → 0<p)) ∨
    (1≤s ∧ s≤6 ∧ q≤31 ∧ (s=6 → q=31 → 0<p)) ∨ (7≤s ∧ s≤8 ∧ q≤29) := by
  have hs : s=0 ∨ s=1 ∨ s=2 ∨ s=3 ∨ s=4 ∨ s=5 ∨ s=6 ∨ s=7 ∨ s=8 := by
    have := H.1
    omega
  rcases hs with rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> simp [Ledger] at H <;> omega

/- The original forest and the smaller obstruction have separate data.
   M and T refer to the latter. -/
theorem impossible (s p q u n M T : Nat) (H : Ledger s p q u)
    (nn : 12 ≤ n)
    (row : M ≤ 5*q+(n-8)*s)
    (price : T ≤ 10*q+(n-10)*s)
    (save : 0 < p → T+3 ≤ 10*q+(n-10)*s)
    (small : n ≤ 13 → 68*n ≤ 4*M)
    (mid : n = 14 → 106*n ≤ 4*M+2*T)
    (large : 120*n ≤ 4*M+3*T) : False := by
  rcases ranges s p q u H with ⟨z,_,_⟩|⟨_,hs,_,_⟩|⟨_,hs,_⟩
  · subst s
    simp only [Nat.mul_zero] at row price save
    omega
  · have := Nat.mul_le_mul_left (n-8) hs
    by_cases hz : s=6
    · subst s
      omega
    · have h5 := Nat.mul_le_mul_left (n-10) (show s ≤ 5 by omega)
      omega
  · have := Nat.mul_le_mul_left (n-8) hs
    have h8 := Nat.mul_le_mul_left (n-10) hs
    omega

end GapSix
