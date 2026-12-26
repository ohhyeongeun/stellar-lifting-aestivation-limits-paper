/-!
  Stellar Lifting, Aestivation, and Expansion-Horizon Invariants
  Author: Hyeon-Geun Oh (오현근)
  Affiliation: Department of Land Management, College of Humanities and Social Sciences, Cheongju University
  ORCID: https://orcid.org/0009-0007-6327-2520

  Pure Lean 4 (no Mathlib, no `sorry`, no custom `axiom`).
  Note: These theorems formalize internal discrete/order-theoretic invariants
  of the analytical model rather than empirical astrophysical validation.
-/

namespace StellarAestivationInvariants

/-- Exact Landauer energy numerator (in scaled units k_B * ln 2 > 0) is monotone in temperature. -/
theorem landauer_energy_monotone (c t1 t2 : Nat) (h_temp : t2 ≤ t1) :
    c * t2 ≤ c * t1 :=
  Nat.mul_le_mul_left c h_temp

/-- Strict temperature drop yields strictly lower minimum erasure energy when k_B * ln 2 > 0. -/
theorem landauer_energy_strict_drop (c t1 t2 : Nat) (hc : 0 < c) (h_temp : t2 < t1) :
    c * t2 < c * t1 :=
  Nat.mul_lt_mul_of_pos_left h_temp hc

/-- Total bits computable from a fixed energy budget grows weakly as per-bit energy drops. -/
theorem compute_bits_monotone (energy e_low e_high : Nat) (h_pos : 0 < e_low) (h_le : e_low ≤ e_high) :
    energy / e_high ≤ energy / e_low :=
  Nat.div_le_div_left h_le h_pos

/-- Lifting energy strictly below gross fusion yield guarantees positive net energy yield. -/
theorem net_fusion_positive (gross lift_cost : Nat) (h_gt : lift_cost < gross) :
    0 < gross - lift_cost :=
  Nat.sub_pos_of_lt h_gt

/-- Net star-lifting fusion yield is strictly bounded above by total rest-mass energy mc^2.
    Modeled with integer scaling: gross = eta * rest < rest when 0 < eta < scale. -/
theorem fusion_strictly_below_rest_mass (rest_mass eta scale : Nat)
    (h_rest : 0 < rest_mass) (h_eta : eta < scale) :
    (rest_mass * eta) / scale < rest_mass := by
  have h_mul : rest_mass * eta < scale * rest_mass := by
    rw [Nat.mul_comm scale rest_mass]
    exact Nat.mul_lt_mul_of_pos_left h_eta h_rest
  exact Nat.div_lt_of_lt_mul h_mul

/-- Lift-cost subtraction preserves the strict upper bound against total rest mass. -/
theorem net_yield_below_rest_mass (gross lift_cost rest_mass : Nat)
    (h_gross : gross < rest_mass) :
    gross - lift_cost < rest_mass :=
  Nat.lt_of_le_of_lt (Nat.sub_le gross lift_cost) h_gross

/-- Expansion horizon ordering: bound ≤ sub-relativistic ≤ relativistic ≤ event horizon ≤ particle horizon. -/
theorem expansion_horizon_chain
    (d_bound d_subrel d_rel d_eh d_ph : Nat)
    (h1 : d_bound ≤ d_subrel)
    (h2 : d_subrel ≤ d_rel)
    (h3 : d_rel ≤ d_eh)
    (h4 : d_eh ≤ d_ph) :
    d_bound ≤ d_eh ∧ d_subrel ≤ d_ph := by
  constructor
  · exact Nat.le_trans h1 (Nat.le_trans h2 h3)
  · exact Nat.le_trans h2 (Nat.le_trans h3 h4)

/-- Sub-luminal probe reach scaling: if beta1 ≤ beta2 (scaled integers), max reach is monotone. -/
theorem probe_reach_monotone_in_speed (d_eh beta1 beta2 : Nat) (h_beta : beta1 ≤ beta2) :
    d_eh * beta1 ≤ d_eh * beta2 :=
  Nat.mul_le_mul_left d_eh h_beta

/-- Star-lifting lifetime extension: reducing mass raises lifetime numerator monotonically
    when denominator luminosity drops (positive power-law scaling). -/
theorem lifetime_extension_monotone (m_fuel l_low l_high : Nat)
    (h_pos : 0 < l_low) (h_le : l_low ≤ l_high) :
    m_fuel / l_high ≤ m_fuel / l_low :=
  Nat.div_le_div_left h_le h_pos

/-- Gravitationally bound Local Group budget never exceeds total cosmic horizon budget. -/
theorem bound_budget_le_horizon_budget (e_lg e_unbound : Nat) :
    e_lg ≤ e_lg + e_unbound :=
  Nat.le_add_right e_lg e_unbound

end StellarAestivationInvariants
