<!-- RECOVERED FROM OPENCODE SESSION STORE
target: phase29_dependency_phase30_output_2
phase: Phase 29
kind: later_dependency_output
source: sqlite session_part rowid 108772
session_id: ses_d7e9348b4ffecAguVeDDzOovZi
message_id: msg_2931ad8ed001jphTCzQIdJBWKB
timestamp_utc: 2026-12-20T10:59:06.909000+00:00
recovery_classification: R4
note: original stored content follows; nothing was reconstructed.
-->

## Phase 30 report

**Decision: B — PARTIAL DERIVATION.**

No commit, push, publication or Zenodo upload was performed.

### Eq. (3.30) recovered visually

From the original Obukhov–Korotky PDF, printed page 1640, physical PDF page 9, at 600 dpi:

```text
omega_{alpha beta}
  = b_i^? b_j^? omega_{ij}
  = u^lambda ( u_alpha \tilde{nabla}_lambda u_beta
              + b_beta^i \tilde{nabla}_lambda b_{alpha i} )

omega_{ij}
  = b_i^alpha b_j^beta omega_{alpha beta}
  = u^lambda g_{mu nu} b_i^mu \tilde{nabla}_lambda b_j^nu.
```

The derivative is the Riemann–Cartan covariant derivative.

### What this establishes

- `omega_{alpha beta}` is the full material angular velocity as a spacetime tensor.
- It contains the acceleration term `u_alpha \tilde{nabla}_lambda u_beta` in mixed components.
- The material-frame projection is `omega_ij = b_i . D_u b_j` when both indices are spatial.
- Phase 29’s identification of `Omega_ij` with the pure spatial triad rotation is correct only for the purely spatial projection.

### The remaining obstruction

Eq. (3.31) prints

```text
omega^j{}_{.k}   and   omega^i{}_{.k}
```

with a dot placeholder. Whether that dot denotes a time index, a spatial index, or a notation convention is not yet established. Therefore:

- If the dot denotes a time index, acceleration contributes and Phase 29 omitted it.
- If it denotes a spatial index, Phase 29’s cancellation remains a genuine puzzle.

I did not choose an interpretation to make the equations agree.

### Files created

```text
research/v30/ok_equation_330_full_page.png
research/v30/ok_equation_330_crop.png
research/v30/equation_330_literal_transcription.md
research/v30/equation_330_notation_audit.md
research/v30/phase30_report.md
```

### Next decisive step

Locate the paper’s index-notation key or an adjacent equation that shows what the dot in `omega^j{}_{.k}` denotes. Only then can the Phase 29 spacetime transport calculation be corrected.