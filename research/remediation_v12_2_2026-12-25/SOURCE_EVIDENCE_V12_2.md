# Additional primary-source evidence for v12.2

Short equation transcriptions and file hashes only; no third-party full text is redistributed.

| Source | Identifier / version | Bytes | SHA-256 | Use in v12.2 |
| --- | --- | --- | --- | --- |
| F. W. Hehl, P. von der Heyde, G. D. Kerlick, J. M. Nester, *General relativity with spin and torsion: Foundations and prospects*, Rev. Mod. Phys. 48, 393 (1976) | downloaded PDF of the published review | 2,276,931 | `a5aa872c97e88f2a5e72554974166e3c51c5b078889bcf8e531afda4b958bcb9` | p. 409 statement that random-spin inverse-volume scaling is assumed; Sect. 6 semiclassical spin fluid |
| N. Popławski, *Nonsingular, big-bounce cosmology from spinor-torsion coupling*, Phys. Rev. D 85, 107502 (2012) | arXiv:1111.4595v2 HTML (already recorded in v12.1 source evidence: SHA-256 `299ce7513ae388001da50e606d1311161658769f5ea5c98aec76c1d938c79d85`) | 191,309 | same | Dirac branch Eqs. (9)-(26): `ε=h_*T⁴`, `p=ε/3`, `n=h_n T³`, `α=9κ/16`, temperature law Eq. (14)-(15), `T_cr` Eq. (16), `a_cr` Eq. (17), parametric solution Eqs. (20)-(22), velocity jump `v` Eq. (24) |
| Missing-phase recovery investigation 2026-12-21 | curated subset in `evidence/missing_phase_recovery_2026-12-21/` | 18 files | per-file hashes in `CURATION_MANIFEST.json` | dispositions for phases 29, 49A, 49B, 49H, 49K, 49L, 49M |

Key Hehl et al. (1976) quote (p. 409, OCR-cleaned from the downloaded PDF):

> "Certainly, the density of spin-squared for a completely polarized fluid scales as the inverse square of the volume. It is consistent with our view of spinning matter as a continuum to assume such a scaling for randomly oriented particles as well. Of course, such an assumption must be justified physically."

Key Popławski 2012 Dirac-branch relations (Eqs. 11–24):

- `ȧ² + k = (κ/3)(ε − α n²)a²`, `ȧ² + 2aä + k = −κ(p + α n²)a²`, `α = 9κ/16`, `ε = h_* T⁴`, `p = ε/3`, `n = h_n T³`.
- Continuity ⇒ `(1/T − 3α h_n² T/(2h_*))dT + da/a = 0` ⇒ `a = (a_r T_r/T) exp(3α h_n² T²/(4h_*))`.
- `T_cr = (2h_*/(3α h_n²))^{1/2}`, `a_cr = a_r T_r (3eα h_n²/(2h_*))^{1/2}`, `v = (32e/243)^{1/2}(h_*/h_n) a_r T_r`.

Note: the v12.2 script uses the exact equations as derived from continuity and Friedmann; symbolic checks confirm consistency with Eq. (19) and Eq. (24). The Standard Model example uses `g_b=28`, `g_f=90` (`g_*=106.75`, `g_n=67.5`) and `κ=1` in Planck units for illustration only.
