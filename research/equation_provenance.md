# Equation provenance

This file is part of the implementation record. Equations are not treated as
new physical results; they are transcriptions or explicitly labelled
reductions of the cited sources.

## Conventions

The numerical engine uses normalized geometrized units for its default
experiments:

* `G = 1`;
* `c = 1`;
* `kappa = 8*pi*G = 8*pi`;
* `a` is dimensionless in the normalized integrations;
* time and length use the same unit;
* energy density and pressure have inverse-length-squared dimensions;
* `k` is dimensionless and `Lambda` has inverse-length-squared dimensions.

This is a numerical normalization, not an assertion that SI quantities have
been silently converted. SI-to-geometrized conversion is an extension point.

## GR FLRW baseline

The implementation in `core/equations/gr.py` uses:

* FLRW metric and first Friedmann equation from the implementation brief;
* `H = a_dot/a`;
* acceleration equation
  `a_ddot/a = -(kappa/6)*(rho + 3*p) + Lambda/3`;
* continuity equation
  `rho_dot + 3*H*(rho+p) = 0`;
* constant-equation-of-state scaling
  `rho_i(a) = rho_i0*a**(-3*(1+w_i))`.

These are the standard FLRW equations. The code separates matter
(`w=0`), radiation (`w=1/3`), and vacuum (`w=-1`).

## Effective Einstein–Cartan spin fluid

The source verification was performed against:

* Cubero & Popławski, *Analysis of Big Bounce in Einstein–Cartan Cosmology*,
  Class. Quantum Grav. 37 (2020) 025011,
  DOI `10.1088/1361-6382/ab5cb9`, equations (1), (9), (10)–(12);
* Popławski, *Universe in a black hole in Einstein–Cartan gravity*,
  Astrophys. J. 832 (2016) 96, DOI `10.3847/0004-637X/832/2/96`,
  arXiv:1410.3881, equations (6), (8)–(15), (17)–(19);
* Popławski, *Gravitational collapse of a fluid with torsion into a universe
  in a black hole*, JETP 132 (2021) 374, DOI
  `10.1134/S1063776121030092`, arXiv:2008.02136, equations (1), (9)–(14),
  (22)–(30).

For the randomly oriented spin-fluid average used by these sources:

`s^2 = (1/8) * (hbar*c*n_f)^2`

and

`rho_eff = rho - kappa*s^2/4`
`p_eff   = p   - kappa*s^2/4`.

Writing `alpha = kappa*(hbar*c)^2/32` gives the source form:

`rho_eff = rho - alpha*n_f^2`
`p_eff   = p   - alpha*n_f^2`.

The code stores `n_f` and `alpha` separately. It does not combine an
independently defined `s^2` with `alpha*n_f^2`, which would double-count or
mix conventions. In normalized units with `hbar=c=1`, the default
source-derived coefficient is `alpha=kappa/32`; it remains a documented
model parameter so a future unit system can replace it.

For conserved fermion number:

`n_f = n_f0*a**(-3)`, hence `alpha*n_f**2` scales as `a**(-6)`.

## Kantowski–Sachs source equations

Popławski, *A nonsingular, anisotropic universe in a black hole with torsion
and particle production*, General Relativity and Gravitation 53 (2021) 18,
DOI `10.1007/s10714-021-02790-7`, arXiv:2007.11556, equations (1), (9)–(16),
(18), and (23)–(26), gives the sourced system used by
`core/models/anisotropic.py`:

`(Y_dot**2 + 1)/Y**2 + 2*X_dot*Y_dot/(X*Y) = kappa*rho_eff`

`(Y_dot**2 + 1)/Y**2 + 2*Y_ddot/Y = -kappa*p_eff`

`X_ddot/X + Y_ddot/Y + X_dot*Y_dot/(X*Y) = -kappa*p_eff`.

The code adds an optional cosmological-constant source as `+Lambda` in the
constraint and acceleration source terms, equivalent to treating it as
`rho_Lambda=Lambda/kappa`, `p_Lambda=-Lambda/kappa`.

Directional quantities are transcribed from equations (15), (16), and (25):

`a_mean = (X*Y**2)**(1/3)`
`H_X = X_dot/X`
`H_Y = Y_dot/Y`
`H_mean = (H_X + 2*H_Y)/3`
`sigma^2 = (H_X - H_Y)**2/3`.

The exact paper warns that the Kantowski–Sachs scenario is approximate and
should ultimately be replaced by a more general geometry tending to a
3-sphere. The application therefore labels this module
`RESEARCH PROTOTYPE`.

## Reduced collapse model

The collapse prototype uses the homogeneous closed reduction of the sourced
scale-factor equation in Popławski arXiv:2008.02136 equation (30), or the
corresponding spinless limit:

`a_dot**2 + 1 = (kappa/3) * (rho_rad0*a0**4/a**2
                  - spin0*a0**6/a**4)`.

The implementation generalizes this reduced equation to separately tracked
matter, radiation, vacuum, and source-derived spin terms so the same
validation machinery can be used. It does **not** solve the full Tolman
metric equations (2)–(14), and it does not claim to model inhomogeneous
collapse, matching, trapped surfaces, or numerical relativity.

## Observational comparison

Planck Collaboration, *Planck 2018 results. VI. Cosmological parameters*,
Astronomy & Astrophysics 641 (2020) A6,
DOI `10.1051/0004-6361/201833910`, arXiv:1807.06209, provides the seeded
background constraints `H0 = 67.4 +/- 0.5 km/s/Mpc`,
`Omega_m = 0.315 +/- 0.007`, and `sigma8 = 0.811 +/- 0.006` in its abstract.

The app can compare a dimensionless background configuration to
`Omega_m` and `Omega_Lambda` only as a normalized, user-specified
background diagnostic. It does not claim a calibrated Hubble result.
CMB spectra, perturbations, lensing, and `sigma8` predictions are marked
`NOT IMPLEMENTED` because background ODEs alone cannot calculate them.

## Numerical method provenance

`scipy.integrate.solve_ivp` is used as documented by the SciPy API reference:

https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html

The application records solver method, tolerances, maximum step, event
configuration, success flag, status code, and message in every manifest.
