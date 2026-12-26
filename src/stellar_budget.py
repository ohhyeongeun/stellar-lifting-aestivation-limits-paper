"""Reproducible astrophysics, star-lifting, computation-bound, and cosmology model.

All physical constants use exact SI definitions (CODATA 2018/2022) and IAU 2015
Resolution B3 nominal solar conversion constants (Prsa et al. 2016), plus
Planck 2018 cosmological parameters (Aghanim et al. 2020) and Fixsen (2009)
for the present CMB temperature.
"""

from __future__ import annotations

import json
import math
from dataclasses import dataclass, asdict
from typing import Dict, List, Tuple

# ---------------------------------------------------------------------------
# Fundamental SI & Astronomical Constants (exact or published standard values)
# ---------------------------------------------------------------------------
C_LIGHT: float = 299_792_458.0                # m s^-1 (exact, SI)
K_BOLTZMANN: float = 1.380_649e-23            # J K^-1 (exact, SI)
H_PLANCK: float = 6.626_070_15e-34            # J s (exact, SI)
H_BAR: float = H_PLANCK / (2.0 * math.pi)     # J s
G_NEWTON: float = 6.674_30e-11                # m^3 kg^-1 s^-2 (CODATA)
LN2: float = math.log(2.0)

# IAU 2015 Resolution B3 nominal solar constants (Prsa et al. 2016, AJ 152, 41)
GM_SUN: float = 1.327_124_4e20                # m^3 s^-2 (exact nominal)
L_SUN: float = 3.828e26                       # W (exact nominal)
R_SUN: float = 6.957e8                        # m (exact nominal)
M_SUN: float = GM_SUN / G_NEWTON              # kg (~1.98841e30 kg)
T_EFF_SUN: float = 5772.0                     # K (exact nominal)

# Time & distance conversions
SEC_PER_YEAR: float = 365.25 * 86_400.0       # Julian year, s
LY_IN_M: float = C_LIGHT * SEC_PER_YEAR       # Light-year in m
PC_IN_M: float = 3.085_677_581_491_367e16     # Parsec in m (IAU 2012)
MPC_IN_M: float = PC_IN_M * 1e6
GLY_IN_M: float = LY_IN_M * 1e9
GYR_IN_S: float = SEC_PER_YEAR * 1e9

# Nuclear fusion efficiency (pp-chain net H -> He-4 mass defect fraction)
ETA_FUSION_PP: float = 0.007                  # ~0.7% of fused hydrogen mass
DEFAULT_H_MASS_FRACTION: float = 0.71         # Typical Population I solar X

# CMB & Cosmological Parameters (Fixsen 2009; Planck 2018 TT,TE,EE+lowE+lensing)
T_CMB_0: float = 2.72548                      # K (Fixsen 2009, ApJ 707, 916)
H0_KM_S_MPC: float = 67.36                    # km s^-1 Mpc^-1 (Planck 2018)
OMEGA_M: float = 0.3153                       # Matter density parameter
OMEGA_LAMBDA: float = 1.0 - OMEGA_M           # Flat LCDM (0.6847)
# Photons (T_CMB_0) plus three massless neutrino species (N_eff = 3.046). Only the
# particle horizon is sensitive to it (~2%); the induced curvature (~9e-5) is neglected.
OMEGA_R: float = 2.473e-5 * (1.0 + 0.2271 * 3.046) / (67.36 / 100.0) ** 2
H0_SI: float = (H0_KM_S_MPC * 1e3) / MPC_IN_M # s^-1


@dataclass(frozen=True)
class StarRecord:
    """Verified physical properties for a nearby stellar or brown-dwarf object."""

    name: str
    system: str
    spectral_type: str
    distance_ly: float
    mass_msun: float
    luminosity_lsun: float
    is_main_sequence_fusion: bool
    source_note: str


# Curated, incomplete nearby sample (within ~12 ly / ~3.7 pc). It is NOT a census: known
# systems such as WISE 0855-0714, EZ Aquarii, Struve 2398, Groombridge 34, DX Cancri and
# GJ 1061 are omitted, so sample totals are lower bounds for this volume.
# Sources: RECONS, Reyle et al. (2021)
# 10 pc Gaia EDR3 catalog, and well-measured binary/interferometric literature.
NEARBY_STARS: Tuple[StarRecord, ...] = (
    StarRecord("Sun (Sol)", "Solar System", "G2V", 0.0, 1.000, 1.000, True, "IAU 2015 B3"),
    StarRecord("Proxima Centauri", "Alpha Centauri", "M5.5Ve", 4.2465, 0.1221, 0.0017, True, "Kervella et al. / RECONS"),
    StarRecord("Alpha Centauri A", "Alpha Centauri", "G2V", 4.344, 1.0788, 1.519, True, "Mass: Akeson et al. 2021"),
    StarRecord("Alpha Centauri B", "Alpha Centauri", "K1V", 4.344, 0.9092, 0.500, True, "Mass: Akeson et al. 2021"),
    StarRecord("Barnard's Star", "Barnard's Star", "M4.0V", 5.9629, 0.161, 0.0035, True, "Gaia / RECONS"),
    StarRecord("Luhman 16 A", "Luhman 16", "L8", 6.503, 0.032, 0.000022, False, "Brown dwarf; non-MS"),
    StarRecord("Luhman 16 B", "Luhman 16", "T1", 6.503, 0.027, 0.000014, False, "Brown dwarf; non-MS"),
    StarRecord("Wolf 359", "Wolf 359", "M6V", 7.856, 0.110, 0.0010, True, "RECONS / Gaia"),
    StarRecord("Lalande 21185", "Lalande 21185", "M2V", 8.0344, 0.389, 0.025, True, "RECONS / Gaia"),
    StarRecord("Sirius A", "Sirius", "A1V", 8.60, 2.063, 25.4, True, "Bond et al. / Gaia"),
    StarRecord("Sirius B", "Sirius", "DA2", 8.60, 1.018, 0.026, False, "White dwarf; remnant"),
    StarRecord("Luyten 726-8 A (BL Ceti)", "Luyten 726-8", "M5.5V", 8.77, 0.122, 0.00095, True, "RECONS / Gaia"),
    StarRecord("Luyten 726-8 B (UV Ceti)", "Luyten 726-8", "M6V", 8.77, 0.116, 0.00075, True, "RECONS / Gaia"),
    StarRecord("Ross 154", "Ross 154", "M3.5V", 9.7063, 0.177, 0.0038, True, "RECONS / Gaia"),
    StarRecord("Ross 248", "Ross 248", "M6V", 10.306, 0.145, 0.0018, True, "RECONS / Gaia"),
    StarRecord("Epsilon Eridani", "Epsilon Eridani", "K2V", 10.475, 0.820, 0.340, True, "RECONS / Gaia"),
    StarRecord("Lacaille 9352", "Lacaille 9352", "M0.5V", 10.7241, 0.479, 0.033, True, "RECONS / Gaia"),
    StarRecord("Ross 128", "Ross 128", "M4V", 11.007, 0.176, 0.0036, True, "RECONS / Gaia"),
    StarRecord("61 Cygni A", "61 Cygni", "K5V", 11.404, 0.700, 0.153, True, "RECONS / Gaia"),
    StarRecord("61 Cygni B", "61 Cygni", "K7V", 11.404, 0.630, 0.085, True, "RECONS / Gaia"),
    StarRecord("Procyon A", "Procyon", "F5IV-V", 11.437, 1.478, 6.93, True, "Mass: Bond et al. 2015"),
    StarRecord("Procyon B", "Procyon", "DQZ", 11.437, 0.592, 0.00049, False, "White dwarf; mass: Bond et al. 2015"),
    StarRecord("Epsilon Indi A", "Epsilon Indi", "K5V", 11.867, 0.754, 0.220, True, "RECONS / Gaia"),
    StarRecord("Tau Ceti", "Tau Ceti", "G8V", 11.912, 0.783, 0.520, True, "RECONS / Gaia"),
)


def main_sequence_lifetime_yr(
    mass_msun: float, alpha: float = 3.5, t_sun_yr: float = 1.0e10
) -> float:
    """Scaling main-sequence lifetime tau = tau_sun * (M / M_sun)^(1 - alpha)."""
    if mass_msun <= 0.0:
        raise ValueError("mass_msun must be positive")
    return t_sun_yr * (mass_msun ** (1.0 - alpha))


def solar_star_lifting_budget(
    target_mass_msun: float = 0.08,
    alpha_low: float = 3.5,
    alpha_high: float = 4.0,
    eta_fusion: float = ETA_FUSION_PP,
    h_fraction: float = DEFAULT_H_MASS_FRACTION,
    natural_core_burn_fraction: float = 0.10,  # hydrogen fused on the MS, in units of M_sun
) -> Dict[str, float]:
    """Compute energy, lifting cost, and lifetime extension for star lifting the Sun."""
    if not (0.0 < target_mass_msun < 1.0):
        raise ValueError("target_mass_msun must lie strictly between 0 and 1")

    lifted_mass_msun = 1.0 - target_mass_msun
    lifted_mass_kg = lifted_mass_msun * M_SUN

    # Gravitational potential energy per unit mass to escape from solar photosphere:
    # u_esc = GM_sun / R_sun (minimum escape from surface; core material requires ~2-3x more)
    u_esc_surface_j_per_kg = GM_SUN / R_SUN
    lift_cost_surface_j = lifted_mass_kg * u_esc_surface_j_per_kg
    lift_cost_solar_years = lift_cost_surface_j / (L_SUN * SEC_PER_YEAR)

    # Rest-mass energy vs. hydrogen fusion energy bounds
    total_rest_mass_j = M_SUN * C_LIGHT**2
    lifted_rest_mass_j = lifted_mass_kg * C_LIGHT**2
    lifted_h_mass_kg = lifted_mass_kg * h_fraction
    lifted_fusion_gross_j = lifted_h_mass_kg * eta_fusion * C_LIGHT**2
    lifted_fusion_net_j = lifted_fusion_gross_j - lift_cost_surface_j

    # Baseline natural main-sequence burn: ~0.10 M_sun of *hydrogen* is fused, so the
    # hydrogen mass fraction must not be applied a second time. The result has to cover
    # the energy radiated over ~10 Gyr.
    natural_ms_fusion_j = (natural_core_burn_fraction * M_SUN) * eta_fusion * C_LIGHT**2
    natural_ms_energy_radiated_j = L_SUN * 1.0e10 * SEC_PER_YEAR

    # Remaining convective low-mass star lifetime if reduced to target_mass_msun
    tau_low_alpha_yr = main_sequence_lifetime_yr(target_mass_msun, alpha=alpha_low)
    tau_high_alpha_yr = main_sequence_lifetime_yr(target_mass_msun, alpha=alpha_high)

    return {
        "m_sun_kg": M_SUN,
        "l_sun_w": L_SUN,
        "r_sun_m": R_SUN,
        "target_mass_msun": target_mass_msun,
        "lifted_mass_msun": lifted_mass_msun,
        "lifted_mass_kg": lifted_mass_kg,
        "u_esc_surface_j_per_kg": u_esc_surface_j_per_kg,
        "lift_cost_surface_j": lift_cost_surface_j,
        "lift_cost_solar_years": lift_cost_solar_years,
        "natural_ms_energy_radiated_j": natural_ms_energy_radiated_j,
        "natural_ms_fusion_j": natural_ms_fusion_j,
        "lifted_fusion_gross_j": lifted_fusion_gross_j,
        "lifted_fusion_net_j": lifted_fusion_net_j,
        "lift_to_fusion_ratio": lift_cost_surface_j / lifted_fusion_gross_j,
        "lifted_rest_mass_j": lifted_rest_mass_j,
        "total_rest_mass_j": total_rest_mass_j,
        "fusion_vs_rest_mass_ratio": lifted_fusion_gross_j / total_rest_mass_j,
        "tau_extended_alpha_3_5_yr": tau_low_alpha_yr,
        "tau_extended_alpha_4_0_yr": tau_high_alpha_yr,
        "lifetime_extension_factor_3_5": tau_low_alpha_yr / 1.0e10,
        "lifetime_extension_factor_4_0": tau_high_alpha_yr / 1.0e10,
    }


def nearby_neighborhood_budget(
    stars: Tuple[StarRecord, ...] = NEARBY_STARS,
    eta_fusion: float = ETA_FUSION_PP,
    h_fraction: float = DEFAULT_H_MASS_FRACTION,
    target_mass_msun: float = 0.08,
) -> Dict[str, object]:
    """Aggregate luminosity, mass, fusion, and rest-mass budgets for the sample."""
    total_mass_msun = 0.0
    total_luminosity_lsun = 0.0
    ms_fusion_j = 0.0
    lifted_ms_mass_msun = 0.0
    remnant_or_bd_mass_msun = 0.0

    for s in stars:
        total_mass_msun += s.mass_msun
        total_luminosity_lsun += s.luminosity_lsun
        if s.is_main_sequence_fusion:
            # Stars above 0.08 M_sun can be star-lifted down to 0.08 M_sun
            liftable = max(0.0, s.mass_msun - target_mass_msun)
            lifted_ms_mass_msun += liftable
            ms_fusion_j += (liftable * M_SUN * h_fraction) * eta_fusion * C_LIGHT**2
        else:
            remnant_or_bd_mass_msun += s.mass_msun

    total_mass_kg = total_mass_msun * M_SUN
    total_luminosity_w = total_luminosity_lsun * L_SUN
    total_rest_mass_j = total_mass_kg * C_LIGHT**2

    return {
        "n_objects": len(stars),
        "n_systems": len({s.system for s in stars}),
        "total_mass_msun": total_mass_msun,
        "total_mass_kg": total_mass_kg,
        "total_luminosity_lsun": total_luminosity_lsun,
        "total_luminosity_w": total_luminosity_w,
        "lifted_ms_mass_msun": lifted_ms_mass_msun,
        "remnant_or_bd_mass_msun": remnant_or_bd_mass_msun,
        "lifted_ms_fusion_j": ms_fusion_j,
        "total_rest_mass_j": total_rest_mass_j,
    }


def cosmic_structure_scales(
    mw_stars: float = 2.0e11,
    mw_avg_mass_msun: float = 0.5,
    mw_lum_lsun: float = 3.0e10,
    lg_stellar_mass_msun: float = 1.5e11,
    lg_lum_lsun: float = 1.0e11,
    lg_total_mass_msun: float = 3.0e12,
    eta_fusion: float = ETA_FUSION_PP,
    h_fraction: float = DEFAULT_H_MASS_FRACTION,
) -> Dict[str, Dict[str, float]]:
    """Order-of-magnitude scaling for Milky Way and gravitationally bound Local Group."""
    mw_stellar_mass_kg = mw_stars * mw_avg_mass_msun * M_SUN
    lg_stellar_mass_kg = lg_stellar_mass_msun * M_SUN
    lg_total_mass_kg = lg_total_mass_msun * M_SUN

    # Assume ~50% of stellar mass is liftable hydrogen-rich envelope on average
    mw_fusion_j = mw_stellar_mass_kg * 0.5 * h_fraction * eta_fusion * C_LIGHT**2
    lg_fusion_j = lg_stellar_mass_kg * 0.5 * h_fraction * eta_fusion * C_LIGHT**2

    return {
        "milky_way": {
            "stars": mw_stars,
            "stellar_mass_msun": mw_stars * mw_avg_mass_msun,
            "luminosity_w": mw_lum_lsun * L_SUN,
            "approx_lifted_fusion_j": mw_fusion_j,
            "stellar_rest_mass_j": mw_stellar_mass_kg * C_LIGHT**2,
        },
        "local_group": {
            "stellar_mass_msun": lg_stellar_mass_msun,
            "total_dynamical_mass_msun": lg_total_mass_msun,
            "luminosity_w": lg_lum_lsun * L_SUN,
            "approx_lifted_fusion_j": lg_fusion_j,
            "stellar_rest_mass_j": lg_stellar_mass_kg * C_LIGHT**2,
            "total_mass_energy_j": lg_total_mass_kg * C_LIGHT**2,
        },
    }


def landauer_energy_per_bit(temperature_k: float) -> float:
    """Landauer minimum energy dissipated per irreversible bit erasure: k_B T ln 2."""
    if temperature_k <= 0.0:
        raise ValueError("temperature_k must be strictly positive")
    return K_BOLTZMANN * temperature_k * LN2


def de_sitter_temperature_k(omega_lambda: float = OMEGA_LAMBDA, h0_si: float = H0_SI) -> float:
    """Gibbons-Hawking temperature of the asymptotic de Sitter horizon."""
    h_ds = h0_si * math.sqrt(omega_lambda)
    return (H_BAR * h_ds) / (2.0 * math.pi * K_BOLTZMANN)


def margolus_levitin_max_ops_per_sec(energy_j: float) -> float:
    """Margolus-Levitin quantum speed limit: nu_max = 2E / (pi * hbar) = 4E / h."""
    if energy_j < 0.0:
        raise ValueError("energy_j must be non-negative")
    return 4.0 * energy_j / H_PLANCK


def bekenstein_entropy_bound_bits(energy_j: float, radius_m: float) -> float:
    """Bekenstein bound in bits: I <= (2 pi R E) / (hbar c ln 2)."""
    if energy_j < 0.0 or radius_m < 0.0:
        raise ValueError("energy_j and radius_m must be non-negative")
    return (2.0 * math.pi * radius_m * energy_j) / (H_BAR * C_LIGHT * LN2)


def aestivation_and_compute_bounds() -> Dict[str, float]:
    """Compare Landauer limits across cosmic temperature regimes."""
    t_ds = de_sitter_temperature_k()
    e_room = landauer_energy_per_bit(300.0)
    e_cmb = landauer_energy_per_bit(T_CMB_0)
    e_1k = landauer_energy_per_bit(1.0e-3)  # 1 mK illustrative practical cryogenic radiator
    e_ds = landauer_energy_per_bit(t_ds)

    sun_budget = solar_star_lifting_budget()
    sun_fusion_j = sun_budget["lifted_fusion_gross_j"]
    sun_rest_j = sun_budget["total_rest_mass_j"]

    return {
        "t_cmb_0_k": T_CMB_0,
        "t_de_sitter_k": t_ds,
        "landauer_300k_j": e_room,
        "landauer_cmb_j": e_cmb,
        "landauer_1mk_j": e_1k,
        "landauer_ds_j": e_ds,
        "gain_ds_vs_cmb": e_cmb / e_ds,
        "gain_ds_vs_300k": e_room / e_ds,
        "gain_1mk_vs_cmb": e_cmb / e_1k,
        "sun_fusion_bits_cmb": sun_fusion_j / e_cmb,
        "sun_fusion_bits_ds": sun_fusion_j / e_ds,
        "sun_rest_bits_ds": sun_rest_j / e_ds,
        "margolus_levitin_1j_ops_per_s": margolus_levitin_max_ops_per_sec(1.0),
        # The bound takes an energy, not a power: use the energy the Sun emits in 1 s.
        "margolus_levitin_lsun_1s_energy_ops_per_s": margolus_levitin_max_ops_per_sec(L_SUN * 1.0),
        "bekenstein_1kg_1m_bits": bekenstein_entropy_bound_bits(C_LIGHT**2, 1.0),
    }


def _simpson_integrate(func, a_lo: float, a_hi: float, n: int = 4000) -> float:
    """Composite Simpson quadrature (even n) requiring no external dependencies."""
    if n % 2 != 0:
        n += 1
    h = (a_hi - a_lo) / n
    s = func(a_lo) + func(a_hi)
    for i in range(1, n):
        x = a_lo + i * h
        s += (4.0 if i % 2 == 1 else 2.0) * func(x)
    return s * h / 3.0


def _coasting_integral(beta: float, omega_m: float, omega_l: float, omega_r: float) -> float:
    """Dimensionless comoving range of an unpowered probe (peculiar momentum ~ 1/a)."""

    def integrand(u: float) -> float:
        expansion = math.sqrt(omega_r * (u**4) + omega_m * (u**3) + omega_l)
        if beta >= 1.0:
            return 1.0 / expansion
        q = beta / math.sqrt(1.0 - beta**2) * u
        return q / math.sqrt(1.0 + q**2) / expansion

    return _simpson_integrate(integrand, 0.0, 1.0, n=4000)


def cosmic_expansion_horizons(
    omega_m: float = OMEGA_M,
    omega_l: float = OMEGA_LAMBDA,
    omega_r: float = OMEGA_R,
    h0_si: float = H0_SI,
    speeds_c: Tuple[float, ...] = (0.01, 0.1, 0.2, 0.5, 0.9, 0.99, 1.0),
) -> Dict[str, object]:
    """Compute flat LCDM particle horizon, event horizon, and probe reachability.

    Two cases are reported for a probe launched today (a=1) at speed beta = v/c:
      * powered: thrust holds the local peculiar velocity constant forever, so
            chi_max = beta * int_1^inf c da / (a^2 H(a));
      * coasting: no thrust after launch, so peculiar momentum redshifts as 1/a and
            v(a)/c = q / sqrt(1 + q^2) with q = gamma * beta / a.
    Since a=1 is the present epoch, proper distance today equals comoving distance.
    """
    # Integrate in u = 1/a from u=0 (a=inf) to u=1 (a=1) for numerical exactness:
    # da / a^2 = -du, so int_1^inf da / (a^2 E(a)) = int_0^1 du / sqrt(omega_m * u^3 + omega_l)
    inv_h0_gly = (C_LIGHT / h0_si) / GLY_IN_M

    eh_dimensionless = _simpson_integrate(
        lambda u: 1.0 / math.sqrt(omega_r * (u**4) + omega_m * (u**3) + omega_l), 0.0, 1.0, n=4000
    )
    event_horizon_now_gly = inv_h0_gly * eh_dimensionless

    # Particle horizon today: int_0^1 da / (a^2 E(a)) = int_1^inf du / sqrt(om u^3 + ol)
    # Substitute y = 1/sqrt(u) -> u = y^-2, du = -2 y^-3 dy: y from 0 to 1.
    # Radiation (omega_r u^4) is included; dropping it overestimates the result by ~2%.
    ph_dimensionless = _simpson_integrate(
        lambda y: 2.0 / math.sqrt(omega_m + omega_r / (y**2) + omega_l * (y**6)) if y > 0.0 else 0.0,
        0.0,
        1.0,
        n=40000,
    )
    particle_horizon_now_gly = inv_h0_gly * ph_dimensionless

    # Asymptotic de Sitter horizon radius R_dS = c / H_dS
    h_ds = h0_si * math.sqrt(omega_l)
    r_ds_gly = (C_LIGHT / h_ds) / GLY_IN_M

    probe_reach: List[Dict[str, float]] = []
    for beta in speeds_c:
        d_now_gly = beta * event_horizon_now_gly
        coasting_gly = inv_h0_gly * _coasting_integral(beta, omega_m, omega_l, omega_r)
        vol_fraction_vs_eh = beta**3
        vol_fraction_vs_obs = (d_now_gly / particle_horizon_now_gly) ** 3
        probe_reach.append(
            {
                "beta_v_over_c": beta,
                "max_comoving_distance_gly": d_now_gly,
                "coasting_comoving_distance_gly": coasting_gly,
                "volume_fraction_of_event_horizon": vol_fraction_vs_eh,
                "volume_fraction_of_observable_universe": vol_fraction_vs_obs,
            }
        )

    return {
        "h0_km_s_mpc": H0_KM_S_MPC,
        "omega_m": omega_m,
        "omega_lambda": omega_l,
        "omega_radiation": omega_r,
        "hubble_radius_gly": inv_h0_gly,
        "particle_horizon_now_gly": particle_horizon_now_gly,
        "event_horizon_now_gly": event_horizon_now_gly,
        "asymptotic_ds_horizon_gly": r_ds_gly,
        "probe_reach_from_today": probe_reach,
    }


def generate_summary() -> Dict[str, object]:
    """Generate the complete JSON-serializable numerical results dictionary."""
    return {
        "solar_star_lifting": solar_star_lifting_budget(),
        "nearby_sample": nearby_neighborhood_budget(),
        "cosmic_scales": cosmic_structure_scales(),
        "aestivation_and_compute": aestivation_and_compute_bounds(),
        "expansion_horizons": cosmic_expansion_horizons(),
    }


if __name__ == "__main__":
    print(json.dumps(generate_summary(), indent=2))
