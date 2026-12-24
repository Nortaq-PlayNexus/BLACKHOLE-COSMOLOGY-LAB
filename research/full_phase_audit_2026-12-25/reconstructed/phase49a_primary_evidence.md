# Phase 49A primary-export evidence (v13 correction of v12.2 misclassification)

- Source export: `<BACKUP_ARCHIVE>/blackhole_cosmology_lab_v1.json`
- Export bytes: 24813844
- Export SHA-256: `528e134f96966f50a47fdda508e998e2ec6206bfce07e8c0ee73a1cb6d1be0b8`
- Message index 1493 (type `user`) is the Phase 49 prompt; index 1494 (type `assistant`) is the assistant response.

## Response excerpt (message 1494, verbatim first 700 chars)

```text

I cannot honestly complete Phase 49 in this response.

What is verified from the stated conventions:

```text
nabla_alpha(u_(mu S_nu)beta)
  = (1/2)[
      (nabla_alpha u_mu) S_nu_beta
      + u_mu Q_alpha_nu_beta
      + (nabla_alpha u_nu) S_mu_beta
      + u_nu Q_alpha_mu_beta
    ]
```

and differentiated Frenkel:

```text
u^nu Q_alpha_nu_beta
  + (nabla_alpha u^nu) S_nu_beta = 0.
```

The projector derivative is

```text
nabla^mu h^{alpha beta}
  = -(nabla^mu u^alpha)u^beta
    - u^alpha(nabla^mu u^beta).
```

The full divergence nevertheless contains the second-derivative contraction

```text
nabla^mu Q_alpha_rho_sigma,
```

which cannot be eliminated without a curvature commutation id
```

## Required classification

- Attempted: yes (message 1493->1494).
- Completed: no; response begins "I cannot honestly complete Phase 49 in this response" and states "No Phase 49 files were created".
- Recovery class: R5 attempted/refused, no files.
- v12.2 register disposition `NOT_A_PHASE_R5` was inaccurate (derived from the secondary recovery assessment, which missed this export record). v13 canonical disposition: **NOT_COMPLETED**, defect D-008, correction C-037.
- Primary export matches the 2026-12-21 reconciliation register (`prompt_msg_indices 1493`, `report_msg_indices 1494`) and supersedes the conflicting recovery assessment statement.
