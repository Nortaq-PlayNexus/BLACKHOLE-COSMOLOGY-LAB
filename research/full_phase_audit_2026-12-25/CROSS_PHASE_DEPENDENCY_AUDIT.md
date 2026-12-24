# Cross-phase dependency and consistency audit - v13

All checks pass: True (10/10).

## Automated checks

- canonical_rows_104: PASS
- unique_phase_ids: PASS
- all_disposition_enum: PASS
- missing_directories_expected: PASS
- all_dependency_refs_resolve: PASS
- math_audit_all_pass: PASS
- legacy_reconstructed_all_pass: PASS
- defect_register_consistent: PASS
- no_unresolved_contradictions_after_supersession: PASS
- global_defects_documented: PASS

## Convention consistency

- **signature_conventions:** Both (+---) and (-+++) tested in normalization/tetrad checks; sign flips handled explicitly (MATH-01/MATH-02).
- **spin_invariant:** S^2=(1/2)S_mu_nu S^mu_nu = sigma_A^2/8 = tilde_sigma^2/4 independent of a; project S_ij=(a^2/2)sigma_ij, S^ij=sigma^ij/(2a^2).
- **spin_tensor_conversion:** s_P = 2 S_OK/BHL/PBO; s_P^2=4 S_OK^2; q_Pop=kappa s_P^2/4=kappa S_OK^2; (kappa/4) equality.
- **micro_average:** Fixed-magnitude spin-1/2 s_P^2=(hbar n)^2/4 (alpha=kappa/16); quantum Casimir 3/4 (alpha=3kappa/16); literature 1/8 is an assumed convention (Hehl et al. 1976 p.409); PBO printed S^2 is 2x its own spin-1/2 value and 4x Poplawski-converted.
- **torsion_convention:** Q^lambda_{mu nu}=Gamma^lambda_{[mu nu]} (1/2 antisymmetrised); s_P=2S_OK conversion; torsion commutator term -T Q applies in Riemann-Cartan (Phase 73).
- **flrw_transport:** dot S_ij + H S_ij=0; S_ij~a^-1, S^ij~a^-5, S^2~a^-6, sigma~a^-3; FLRW/ideal-tetrad scoped, not full torsionful transport.
- **effective_stress:** Spin-fluid rho_eff=rho-q, p_eff=p-q, q=alpha n^2, alpha=kappa(hbar c)^2/32 baseline; Dirac branch rho_eff=epsilon-alpha_D n^2, p_eff=p+alpha_D n^2, alpha_D=9kappa/16 with temperature law.
- **bounce_condition:** At H=0, Lambda=0: 4q > rho+3p; spin-fluid flat radiation a_b=sqrt(q0/rho_r0), NEC/SEC/WEC/DEC violated at bounce; Dirac branch cusp, NEC/SEC/WEC hold, DEC violated.
- **h_sector:** 30x60 and 42x60 selection/projection matrices, ranks 30/42, nullities 30/18; algebraic counts NOT physical degrees of freedom; 12 restricted rows H_(0mu),(ij)=0 ansatz.
- **phase62:** Exponents (-1,-5,-6,-3) both signatures; original corrupt JSON/hard-coded script preserved; clean successor verified.
- **phase49S:** Curvature source antisymmetric in (mu,alpha) for any connection; symmetric projection zero; alternate contraction different ansatz unproven.
- **phase49X:** Gradient automatic zero; Hessian 2A.K; A.K=0 Hessian-level; neighbourhood constancy forces K=0.

## Dependency edges (phases cited by reports)

- Phase 3 → 2
- Phase 4 → 3
- Phase 5 → 4
- Phase 6 → 3, 5
- Phase 7 → 3, 5
- Phase 8 → 4, 5, 6, 7
- Phase 9 → 7, 8
- Phase 10 → 1, 2, 3, 4, 5, 6, 7, 8, 9
- Phase 11 → 6, 8, 9, 10
- Phase 12 → 2, 8, 9, 10, 11
- Phase 13 → 12
- Phase 14 → 5, 10
- Phase 14B → 7, 12
- Phase 14D → 14C
- Phase 14F → 13, 14
- Phase 16 → 15, 17, 18, 26, 27, 28
- Phase 19 → 15, 18
- Phase 20 → 15
- Phase 21 → 15, 20
- Phase 22 → 15
- Phase 23 → 15
- Phase 24 → 15
- Phase 25 → 15
- Phase 27 → 26
- Phase 28 → 26, 27
- Phase 30 → 29
- Phase 33 → 15
- Phase 40 → 39
- Phase 42 → 15
- Phase 43 → 15, 22, 42
- Phase 44 → 15, 43
- Phase 47 → 46
- Phase 48 → 39, 46
- Phase 49D → 49C
- Phase 49E → 49D
- Phase 49F → 49E
- Phase 49G → 45, 49F
- Phase 49I → 49C
- Phase 49J → 49G, 49I
- Phase 49O → 49N
- Phase 49P → 49N
- Phase 49Q → 49N, 49P
- Phase 49R → 49N, 49P
- Phase 49S → 49N, 49P
- Phase 49T → 49N, 49P, 49S
- Phase 49U → 49N, 49S, 49T
- Phase 49V → 49N
- Phase 49W → 49N
- Phase 49X → 49N, 49W
- Phase 49Y → 49W, 49X
- Phase 50 → 49N, 49U, 49W, 49Y
- Phase 51 → 49N
- Phase 53 → 52
- Phase 54 → 52, 53, 55
- Phase 55 → 52, 53, 54
- Phase 56 → 57
- Phase 57 → 56, 58
- Phase 58 → 52, 54, 55, 56, 57, 59
- Phase 59 → 52, 54, 55, 56, 57, 58
- Phase 62 → 55, 59, 61
- Phase 63 → 59
- Phase 64 → 58, 62
- Phase 65 → 58
- Phase 66 → 58, 65
- Phase 67 → 58
- Phase 69 → 68
- Phase 70 → 68, 69
- Phase 71 → 68, 69, 70
- Phase 72 → 68, 69, 70, 71
- Phase 73 → 49Q
- Phase 75 → 74

## Superseded contradictions and successors

- Phase 52: 3H/a^-3 vs corrected H/a^-1 → successor 58/59/62 (D-002)
- Phase 54: a^4-dependent S^2 vs sigma_A^2/8 → successor 55/62 (D-003)
- Phase 49S: symmetric curvature source placement vs antisymmetric curvature → successor 49T/49U (D-004)
- Phase 49X: gradient stationarity wording vs Hessian identity → successor 49Y (D-005)
- Phase 56/57: conditional contradiction on superseded a^-3 premise → successor 58/59 (D-006)
- Phase 62/55/61: S^2=s^2 scalar mixing vs s_P=2S_OK conversion → successor v12.1 C-025; v12.2 C-033/C-034 (D-019)
- Phase 29: acceleration cancellation D_uS=0 vs nonzero Weyssenhoff acceleration term → successor v12.1 C-021/C-029 (D-007)
- Phase 49A: v12.2 NOT_A_PHASE vs primary export attempted/refused → successor v13 D-008/C-037 (D-008)
