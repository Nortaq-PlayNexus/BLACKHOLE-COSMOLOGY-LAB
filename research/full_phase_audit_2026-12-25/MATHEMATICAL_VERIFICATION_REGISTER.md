# Mathematical verification register - v13

Independent v13 checks: 11/11 PASS (ALL PASS).

| Check | Status | Key result |
| --- | --- | --- |
| MATH-01_normalization_dirac_pbo | **PASS** | {"conversion_s": "-2*S*c", "q_equality": true, "dirac_ratio": "1/4", "S2_ok_fixed": "hbar**2*n**2/16", "pbo_printed_over_ok_fixed": "2", "pop_printed_over_fixed": "1/2"} |
| MATH-02_flrw_transport_scaling | **PASS** | {"signatures": {"plus_minus_minus_minus": {"div_lower": "0", "div_equals_zero_for_C_over_a": true, "S_lower_exp": "-1", "S_upper_exp": "-5", "S2_exp": "-6", "S2": "C12**2/a(t)**6"}, "minus_plus_plus_plus": {"div_lower": "0", "div_equals_zero_for_C_over_a": tru |
| MATH-03_h_sector_selection_matrices | **PASS** | {"rank30": 30, "rank42": 42, "free42": 18, "selection_identity_blocks": true} |
| MATH-04_49s_torsion_any_connection | **PASS** | {"curvature_antisym_any_connection": true, "b_symmetric_projection_zero": true, "alternate_contraction_symmetric_nonzero": true} |
| MATH-05_49x_hessian_stationarity | **PASS** | {"gradient_at_origin_max": 0.0, "hessian_matches_2AK": true, "note": "Gradient vanishes automatically; A.K=0 is Hessian-level, not gradient-level."} |
| MATH-06_spin_fluid_bounce | **PASS** | {"models": [{"model": "M1", "alpha_coeff": 0.03125, "q0": 0.04, "a_b": 0.2, "t_b": 0.18509730966224558, "a_ddot": 1047.1975511965973, "R_b": -31415.92653589792, "NEC_b": -416.6666666666664, "SEC_b": -1249.9999999999995, "pass": true}, {"model": "M2", "alpha_co |
| MATH-07_dirac_branch_closure_cusp | **PASS** | {"continuity_coeff": "0", "T_cr_over_T_st": "sqrt(6)/3", "v_eq24_verified": true, "p_eff_over_rho_eff_at_bounce": "3", "numeric": {"T_cr": 0.7847606892775505, "a_cr_over_A": 2.1009223489748683, "v_over_A": 2.5558561876093435, "v_eq24": 2.555856187609344}, "cus |
| MATH-08_phase46_counterexample | **PASS** | {"S12": "A*t*x**2", "S_21": "-A*t*x**2", "Frenkel_holds": true, "D02": "2*A*c*t*x", "divergence_component_2": "-2*A*c*x", "note": "Nonzero for A*c*x != 0; disproves Frenkel-only cancellation; exact sign depends on symmetrization convention, nonzero result veri |
| MATH-09_causal_bound_incompatibility | **PASS** | {"bounce_threshold": "q > (1+3w)rho/4", "causal_bound": "q <= w(1+w)rho/2", "gap_for_overlap": "-(w - 1)*(2*w + 1)/4", "conclusion": "Strictly negative for 0<=w<1; zero at w=1; no overlap in investigated reduced model."} |
| MATH-10_closed_turn_inequality | **PASS** | {"x": "(A + sqrt(A**2 - 4*B))/(2*A)", "conclusion": "Lower closed turn x=q/rho=y_+/A >= 1/2 for real roots A>0."} |
| MATH-11_phase49a_primary_export | **PASS** | {"evidence_file": "reconstructed/phase49a_primary_evidence.md", "export_sha256": "528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8", "message_indices": "1493->1494", "conclusion": "Archived primary-export evidence verifies attempted/refused 49A |


Legacy reconstructed validation: {"phases_checked": 6, "passed": 6, "failed": 0}

Archived cross-checks: v12.1 targets 6/6 PASS; v12.2 resolution checks PASS; reconciliation 2026-12-21 MATH-01..08 8/8 PASS (recorded; key items re-derived in v13).
