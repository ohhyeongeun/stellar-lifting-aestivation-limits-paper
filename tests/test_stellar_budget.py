"""Unit tests verifying numerical consistency and physical invariants."""

import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

import stellar_budget as sb


def test_iau_solar_constants_consistency():
    assert math.isclose(sb.L_SUN, 3.828e26, rel_tol=1e-9)
    assert math.isclose(sb.R_SUN, 6.957e8, rel_tol=1e-9)
    # M_sun should match ~1.9884e30 kg within 0.05%
    assert 1.987e30 < sb.M_SUN < 1.990e30


def test_star_lifting_energy_hierarchy_and_cost():
    res = sb.solar_star_lifting_budget(target_mass_msun=0.08)
    # Lifting cost must be positive and strictly less than gross fusion yield
    assert res["lift_cost_surface_j"] > 0.0
    assert res["lifted_fusion_gross_j"] > res["lift_cost_surface_j"]
    assert res["lifted_fusion_net_j"] > 0.0
    # Lifting from the photosphere (~1.91e11 J/kg) is ~4.3e-4 of pp-chain fusion (~4.47e14 J/kg)
    assert 1.0e-4 < res["lift_to_fusion_ratio"] < 1.0e-3
    # Fusion energy must be strictly below total rest-mass energy mc^2
    assert res["lifted_fusion_gross_j"] < res["lifted_rest_mass_j"] < res["total_rest_mass_j"]
    # Extending down to 0.08 M_sun extends main-sequence lifetime by > 500x
    assert res["tau_extended_alpha_3_5_yr"] > 5.0e12
    assert res["tau_extended_alpha_4_0_yr"] > res["tau_extended_alpha_3_5_yr"]


def test_natural_burn_covers_radiated_energy():
    res = sb.solar_star_lifting_budget()
    ratio = res["natural_ms_fusion_j"] / res["natural_ms_energy_radiated_j"]
    # Fusion must supply what is radiated; ~2% leaves as neutrinos, the rest is rounding.
    assert 1.0 < ratio < 1.1


def test_star_lifting_rejects_invalid_mass():
    with pytest.raises(ValueError):
        sb.solar_star_lifting_budget(target_mass_msun=0.0)
    with pytest.raises(ValueError):
        sb.solar_star_lifting_budget(target_mass_msun=1.0)


def test_nearby_sample_aggregation():
    res = sb.nearby_neighborhood_budget()
    assert res["n_objects"] == len(sb.NEARBY_STARS)
    assert res["n_systems"] >= 15
    # Sirius A dominates luminosity (>25 L_sun), total > 35 L_sun
    assert res["total_luminosity_lsun"] > 35.0
    assert res["lifted_ms_fusion_j"] > 0.0
    assert res["lifted_ms_fusion_j"] < res["total_rest_mass_j"]


def test_landauer_monotonicity_and_aestivation_gain():
    e_300 = sb.landauer_energy_per_bit(300.0)
    e_cmb = sb.landauer_energy_per_bit(sb.T_CMB_0)
    e_1mk = sb.landauer_energy_per_bit(1.0e-3)
    t_ds = sb.de_sitter_temperature_k()
    e_ds = sb.landauer_energy_per_bit(t_ds)

    assert e_300 > e_cmb > e_1mk > e_ds > 0.0
    assert 1.0e-30 < t_ds < 1.0e-29
    # Sandberg et al. (2017) ~10^30 theoretical Landauer gain factor
    gain = e_cmb / e_ds
    assert 1.0e29 < gain < 1.0e32


def test_margolus_levitin_and_bekenstein_bounds():
    ml_1j = sb.margolus_levitin_max_ops_per_sec(1.0)
    # 4 / h ~ 6.0367e33 ops/s per Joule (Margolus & Levitin 1998 cite ~3e33 for cyclic)
    assert 5.0e33 < ml_1j < 7.0e33
    bek = sb.bekenstein_entropy_bound_bits(sb.C_LIGHT**2, 1.0)
    assert bek > 1.0e42


def test_cosmological_horizons_lcdm():
    res = sb.cosmic_expansion_horizons()
    # Planck 2018 flat LCDM: event horizon today ~16.5-17.0 Gly, particle horizon ~46-47 Gly
    eh = res["event_horizon_now_gly"]
    ph = res["particle_horizon_now_gly"]
    assert 15.5 < eh < 18.0
    assert 46.0 < ph < 46.5  # ~47.0 Gly would mean radiation was dropped
    assert eh < ph

    reaches = [r["max_comoving_distance_gly"] for r in res["probe_reach_from_today"]]
    assert reaches == sorted(reaches)
    assert math.isclose(reaches[-1], eh, rel_tol=1e-12)


def test_coasting_probe_never_outruns_powered_probe():
    rows = sb.cosmic_expansion_horizons()["probe_reach_from_today"]
    for r in rows:
        assert r["coasting_comoving_distance_gly"] <= r["max_comoving_distance_gly"] * (1 + 1e-9)
    half_c = next(r for r in rows if r["beta_v_over_c"] == 0.5)
    assert math.isclose(half_c["coasting_comoving_distance_gly"], 4.351, abs_tol=0.01)
