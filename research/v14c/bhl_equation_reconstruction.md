# BHL equation reconstruction

Source: Brechet, Hobson and Lasenby, arXiv:0706.2367v2.

## Inspected equations

- Eq. (22): `S^2=(1/2)S_mn S^mn>=0`.
- Eq. (23): effective Einstein equation `R_mn-(1/2)g_mn R = kappa T^s_mn`.
- Eq. (24): `T^s_mn=(rho_s+p_s)u_m u_n-p_s g_mn-2(g^rho lambda+u^rho u^lambda) nabla_rho[u_(m S_n)lambda]`.
- Eq. (28): `rho_s=rho-kappa S^2`, `p_s=p-kappa S^2`, `p=w rho`.
- Eq. (29): `nabla_lambda(u^lambda S_mu nu)=2u^rho u_[mu nabla_|lambda|(u^lambda S_rho|nu])`.

## Conversion to the project convention

Both sources use `kappa` with `G=c=1`. The project uses `(+---)` and the same `kappa`. The scalar contraction in Eq. (22) is signature-independent for a spatial bivector: raising two spatial indices in either signature gives an even number of minus signs.

The project writes the source as `rho_eff=rho-q`, `p_eff=p-q`, `q=kappa s^2/4`. BHL write `kappa S^2`. If the spin tensors are identified, the coefficients differ by four. The conversion condition is `lambda=1/2` as defined in the notation report.

## What BHL establish

- An effective GR description of the Weyssenhoff fluid after torsion elimination.
- The derivative spin stress structure.
- The spin field equation (29).
- The Frenkel condition is described as arising from a rigorous action variation in the OK formulation.

## What they do not establish here

- The exact normalization of `S_ab` relative to the project.
- A complete constrained principal symbol.
- A causal-domain analysis.
