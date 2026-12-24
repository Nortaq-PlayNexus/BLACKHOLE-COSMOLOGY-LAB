# Phase 29 recovery assessment

**Recovery classification: R3 - partial recovery.** The complete stored Phase 29
status text was recovered from the OpenCode session store; no Phase 29 report
file or deliverable set exists or was recovered.

## What was found

| Source | Result |
|---|---|
| Working tree `research/v29*` | No directory (Phase 29 was never committed) |
| Git history (40 commits, 16 branches, reflog, 39 unreachable blobs) | No `v29` path or commit |
| Archives (1,026 inspected) | No BLACKHOLE Phase 29 entry |
| Filesystem (526,875 files on C: user profile and D:) | Only an unrelated `PHASE_29.md` from another project |
| OpenCode session DB + WAL (15.4 GB raw scan) | One genuine Phase 29 status message in `ses_d7e9348b4ffecAguVeDDzOovZi`, plus later Phase 30 references |

Recovered artifact:
`RECOVERED_ARTIFACTS/opencode_session_store/phase29_status__session_part_row108766.md`
(SHA-256 of original content recorded in `RECOVERY_PROVENANCE_REGISTER.json`).

## What Phase 29 was doing

The mission prompt for the session is headed "Phase 29 onward: Derive, challenge,
and extend the theory". The recovered status says the highest-priority derivation
was to convert the visually confirmed material-frame equation

```text
D_u sigma^{ij} + sigma^{ik} Omega^j{}_k + sigma^{kj} Omega^i{}_k = 0
```

into an exact spacetime transport equation for

```text
S_mu_nu = (1/2) sigma^ij b_i_mu b_j_nu,
```

using

```text
D_u b_i^mu = Omega_i^j b_j^mu - A_i u^mu.
```

Both rotation and acceleration terms cancelled algebraically for antisymmetric
`sigma`, which would imply `D_u S_mu_nu = 0` for all flows. That conflicts with
the Obukhov-Korotky Section 4 proposition tying spin conservation to zero
acceleration. The status records the conflict as **UNRESOLVED** and suggests that
`omega_ij` in Eq. (3.31) is the full material angular velocity of Eq. (3.30),
which contains acceleration and tetrad-connection terms, so identifying it with
the pure spatial triad rotation is unjustified.

## What Phase 29 established (as stored)

- OK Eq. (3.31) is visually confirmed.
- For antisymmetric matrices, the commutator is antisymmetric and the
  anticommutator symmetric.
- Frenkel is structural in the material-tetrad construction.
- `S^2 = sigma^2/4` was reported as verified under the stated definitions.

## What Phase 29 did not establish

- The exact spacetime transport equation.
- The difference tensor against BHL Eq. (29).
- Equivalence or non-equivalence of the formulations.
- The coefficient conversion to `q = kappa*s^2/4`.
- The complete constrained principal symbol or strong hyperbolicity.
- Any committed Phase 29 deliverable. The status explicitly says that creating
  a report claiming otherwise would violate the project rules.

## Dependencies and later handling

- **Phase 30** directly depends on Phase 29. It recovers OK Eq. (3.30) and states
  that the full angular velocity contains acceleration in mixed components. It
  says Phase 29's simplification cannot yet be declared correct or incorrect.
- **Phases 31-32** investigate the dotted index `omega^j{}_{.k}`. They find no
  notation key. The spatial reading tentatively conflicts with Section 4; the
  temporal/mixed reading is consistent but unproven. Phase 32 classifies the
  question **C**.
- **Phase 33 onward** inherits the unresolved notation and transport problem.
  No later phase claims a complete Phase 29 reproduction.

## Contradictions flagged (not silently resolved)

1. **Spin invariant shorthand.** The Phase 29 status states `S^2 = sigma^2/4`.
   Phases 55 and 62 later establish `S^2 = sigma^2/8` when
   `sigma^2 := sigma_ij sigma^ij`, and `S^2 = tilde_sigma^2/4` when
   `tilde_sigma^2 := (1/2) sigma_ij sigma^ij`. The two statements are compatible
   only if Phase 29 used the half-normalized shorthand, which it did not state.
   The notation is unresolved; the later exact check is the stronger result.
2. **Acceleration cancellation.** Phase 29 found rotation and acceleration
   cancelling, implying `D_u S = 0` for all flows, which conflicts with the
   source paper's Section 4. Phase 30-32 did not resolve it. The dotted index
   remains the open question.

## Is a complete original report recoverable?

No. Only the status message exists. There is no report file in the working tree,
git history, archives, or session store. The status is complete as stored but is
not a complete phase report, so it is classified **R3**, not R2.

## Release integrity

The approved v11.0.0 archive covers Phases 30-75 and does not include Phase 29.
This recovery does not change that coverage. If a future release wants to record
the recovered status, it should be added as clearly labelled session evidence in
a new release candidate, not inserted into a historical phase directory. No
change to the approved archive is recommended without human review.
