# Dotted-index evidence

## Source

OK 1987, CQG 4, 1633-1657. Local PDF SHA-256 `f3b41b5cea093e1d318d56afe288acc110ada1ebda57daff5565d81fed2c840d`. Printed page 1640, physical PDF page 9.

## Notation statements found in the paper

- Greek indices `mu,nu,... = 0,1,2,3` are coordinate indices.
- Latin indices `a,b,c,... = 0,1,2,3` are orthonormal tetrad indices.
- Latin `i,j,k,... = 1,2,3` describe spatial fluid characteristics.
- The sentence "Hereafter by the dot we denote substantial derivatives in U_4" refers to a derivative dot, not an index-slot dot.

No explicit definition of a dotted index placeholder was located in the extracted text.

## Occurrence

Eq. (3.31) prints `omega^j{}_{.k}` and `omega^i{}_{.k}`. The dot is in a lower index position before `k`. It does not appear as a dotted time index above a letter.

## Interpretation A: dot is spatial

If `omega^j{}_{.k} := omega^j{}_k`, both indices are spatial. Using `D_u b_i = Omega_i^j b_j - A_i u` and the commutator spin equation, the rotation and acceleration terms tentatively cancel, giving `D_u S_mu_nu = 0` independent of acceleration. That would conflict with the Section 4 proposition tying spin conservation to zero acceleration.

## Interpretation B: dot is temporal or mixed

If the dot denotes the time tetrad index, the contraction includes `omega` components containing `u_alpha tilde{nabla}_lambda u_beta`. Acceleration then survives, which is consistent with the Section 4 proposition.

## Assessment

The source text does not explicitly settle the dot. Interpretation B is favoured by internal consistency with the paper's own proposition, but that is an inference, not a notation-key proof.

**Classification: UNRESOLVED (source-limited).**
