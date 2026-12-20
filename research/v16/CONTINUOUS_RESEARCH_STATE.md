# Continuous research state

```text
current phase: 16
branch: research/v16-variational-spin-action
starting head: b3700a3
last verified result: Phase 15 reduced-model closure theorem
status: PARTIAL; OK Lagrangian located via secondary transcription; direct OK/RS texts still unavailable
validated finding: BHL Eq. (29) plus Frenkel gives D_u S^2+2*Theta*S^2=0 for any acceleration; the secondary OK claim must concern a different spin notion (orientation, per-particle spin or another current)
validated finding: in the local rest frame BHL Eq. (29) reduces to D_u S_ij + Theta S_ij = 0; no ideal tilt/shear source
next automatic action: Phase 17 audit complete in research/v17; next obstruction is Frenkel preservation under acceleration and the constrained zero-speed quotient

phase 17 findings:
- Pasmatsiou et al. full text inspected; 1+3 EC equations recorded but not fully independently rederived
- zero-speed block: Jordan blocks have size at most 2 when c_s^2 != 0
- strong hyperbolicity still unresolved

phase 18/19 findings:
- BHL Eq. (29) gives Theta*S_0i=0 in the rest frame
- Phase 18's tilt inference D_u S_0i=S_ij*A^j assumed Frenkel preservation; it is conditional
- for Theta != 0 and tilt fixed to zero, preservation requires S_ij*A^j=0 (acceleration parallel to spin)
- for Theta=0, tilt can evolve as D_u S_0i=S_ij*A^j and preserve Frenkel; an extra equation is needed
- magnitude D_u S^2+2*Theta*S^2=0 remains valid on the Frenkel surface
- full constrained principal symbol remains unresolved

phase 20:
- BHL does not derive Eq. (29) from an action; OK formulation exists only via Negreanu's secondary transcription
- direct OK/RS texts remain inaccessible (APS 403, third-party host reset)
- Frenkel preservation needs an extra multiplier/supplementary-condition equation
- no invented torque or closure was added
- decision UNRESOLVED

phase 21:
- Ponomarev-Obukhov-Barvinsky 2017 Chapter 4.1 full PDF inspected (pp. 57-61)
- variational action includes material tetrad, specific spin, multipliers; Frenkel automatic from spatial triad
- spin EOM includes material-frame angular velocity Omega; exact BHL Eq. (29) equivalence not proven
- antisymmetric Omega preserves spin magnitude (symbolic check)
- effective stress Eq. (4.7): epsilon_eff=epsilon-c^2 S^2, p_eff=p-c^2 S^2 plus derivative term
- OK 1987 primary text still unavailable

phase 22:
- material-frame connection: Omega_ij=b_i.D b_j antisymmetric; Omega_0i=-A_i
- S_mu_nu=(1/2)sigma^ij b_i_mu b_j_nu gives S^2=sigma^2/4 (verified factor 1/4)
- this is a specific-spin versus density normalization conversion, not a physical discrepancy
- Frenkel is automatic from the spatial triad
- D_u sigma^2=0 for antisymmetric Omega
- BHL Eq. (29) equivalence still not proven
- c^2-to-kappa conversion unresolved

phase 23:
- exact variational spacetime transport not uniquely derived; Omega contraction is OCR-ambiguous and OK primary text unavailable
- BHL Eq. (29) equivalence remains unproven
- Frenkel preservation is structural in the material-triad formulation
- S^2=sigma^2/4 confirmed
- Phase 15 s=2 remains conditionally supported
- principal-symbol readiness: NO

phase 24:
- OK 1987 primary text still not obtained
- rendered page image and text layer of book p. 60 both leave the spin-equation index contraction ambiguous
- two candidate contractions retained; no equation selected without source evidence
- S^2=sigma^2/4 and Frenkel structural preservation remain confirmed
- BHL equivalence, coefficient conversion and principal symbol remain UNRESOLVED

phase 25/26:
- 2017 book: OBTAINED AND INSPECTED (SHA d74dda...)
- printed page 60: INSPECTED; equation glyphs AMBIGUOUS
- original OK 1987: PRIMARY SOURCE RECOVERED AND INSPECTED (C:/Users/PlayNexus/Desktop/bh-lab/Obukhov_Korotky_1987_CQG_4_1633.pdf, SHA f3b41b5c..., 26 pages, CQG 4 (1987) 1633-1657)
- OK Eq. (3.31) was VISUALLY CONFIRMED at 600 dpi: `u^alpha partial_alpha mu^{ij} + mu^{ik} omega^j_{.k} + mu^{kj} omega^i_{.k}=0`, normalized to the commutator Candidate A
- Phase 27 correction: for antisymmetric sigma and Omega, [Omega,sigma] is ANTIsymmetric and {Omega,sigma} is symmetric; D_u sigma is antisymmetric, so the commutator is admissible. Phase 26 had the symmetry labels reversed; its conclusion was unchanged.
- Phase 28 VISUAL CONFIRMATION: OK Eq. (3.31) printed page 1640 reads `u^alpha partial_alpha mu^{ij} + mu^{ik} omega^j_{.k} + mu^{kj} omega^i_{.k}=0`, i.e. normalized `D_u sigma^{ij}+sigma^{ik}Omega^j_k+sigma^{kj}Omega^i_k=0`. Candidate A is source-confirmed.
- The spacetime transport equation and BHL difference tensor remain to be derived.
- OK Proposition (Section 4): spin tensor covariant constancy iff zero acceleration; this is not the magnitude-dilution law
- Frenkel S_mu_nu u^nu=0 is automatic from the material tetrad in both OK and the 2017 book
- variational reconstruction: PARTIAL
- CORRECTED: for antisymmetric sigma and Omega, the commutator [Omega,sigma] is ANTIsymmetric and the anticommutator {Omega,sigma} is symmetric. Candidate A is the commutator and is admissible for antisymmetric D_u sigma. The earlier statement that A is symmetric and B antisymmetric was wrong (Phase 26); it was corrected in Phase 27 and the equation was visually confirmed in Phase 28.
- this index-symmetry result is a NEW DERIVATION, not a source transcription
- S^2=sigma^2/4 and structural Frenkel preservation remain confirmed
- dependent transport, BHL-equivalence and principal-symbol derivations remain UNRESOLVED
```

Active fronts:

- A fundamental theory: blocked by inaccessible full texts and missing action.
- B mathematical structure: reduced matter symbol exists; full EC symbol blocked.
- C physical consequences: reduced bounce is causally inadmissible; no full bounce or collapse result.

No action was committed, pushed or published.
