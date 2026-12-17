# Phase 10 — bounce and causality compatibility

## 1. Direct comparison

For the reduced Weyssenhoff source,

```text
causal bound:            x <= w*(1+w)/2
positive acceleration:   x >  (1+3w)/4
gap:                     (1-w)*(1+2w)/4.
```

For `0<=w<1` the gap is strictly positive. For radiation:

```text
causal:       x <= 2/9 = 0.2222...
acceleration: x >  1/2 = 0.5
gap:          5/18 = 0.2777...
c_s^2 at threshold: -5/3
```

At `w=1` the two expressions meet at `x=1`, where `W=0` and the acoustic speed is undefined. This is not a regular bounce.

The Phase 10 SymPy audit independently proves the gap identity and the strict solution set.

## 2. The ten essential questions

### 1. Does the actual Phase 4 bounce trajectory enter the Phase 9 forbidden region?

Yes. The `a_b=0.2` flat trajectory has `x=0.04*a^-2`. It starts at `x=0.04` and crosses `x=2/9` before the turn.

### 2. At what scale factor does it cross the causal bound?

```text
a = sqrt(0.04/(2/9)) = 0.4242640687.
```

### 3. How much earlier than the predicted bounce?

```text
causal crossing: t=0.1481090
bounce:          t=0.1850973
difference:      0.0369883
```

The crossing is about 20% of the bounce time earlier. In scale factor it occurs at `0.4243` versus `0.2`.

### 4. Does the historical numerical solution remain mathematically integrable after crossing?

Yes. The ODE has a smooth right-hand side for `a>0`, and the independent DOP853 run continues through `x=2/9`, `x=1/2`, `W=0`, and the turn. Mathematical integrability is not physical admissibility.

### 5. Does numerical convergence conceal a physically inadmissible solution?

It can. The solver converges to the solution of the scale-factor ODE, but it does not monitor the characteristics of the matter block. The solution becomes gradient-unstable at `x=2/9`, has `W=0` at `x=2/3`, and reaches the turn with `W<0` and `c_s^2=7/3`. A converged solution of an equation can be outside the domain where the equation is a valid hyperbolic matter model.

### 6. Is the sound-speed expression derived from the correct dynamical matter equations?

It is derived from the declared reduced equations of the selected model:

```text
number conservation
effective energy conservation
effective radial momentum conservation
p=w*rho
q=alpha*n_f^2.
```

It is not derived from the full Weyssenhoff spin-current equations with derivative stress, anisotropy and heat flux.

### 7. Does it represent the actual characteristic speed of the underlying Einstein–Cartan matter system?

Only for the reduced matter block. The full coupled Einstein–Cartan principal symbol has not been constructed. The bound is a necessary condition for that block, not a complete EC characteristic analysis.

### 8. Does the analysis require additional assumptions about barotropic perturbations, entropy, spin transport or background homogeneity?

Yes:

* `p=w*rho` and the perturbation `delta p=w*delta rho`;
* `q=alpha*n_f^2` and `delta q=2*alpha*n*delta n`;
* conserved number density;
* common flow and isotropic effective stress;
* effective rather than simultaneous raw radial conservation;
* a homogeneous background for the acceleration threshold.

The causal-bound derivation is local, but the bounce comparison uses a homogeneous slice.

### 9. Does the bound establish subluminality, hyperbolicity, stability, or some combination?

```text
hyperbolicity of the acoustic block:  yes, when 0<c_s^2<=1
subluminality:                       yes, when c_s^2<=1
marginal gradient stability:          c_s^2>=0
full stability:                      not established
full EC causality:                   not established
```

At `c_s^2=0` the acoustic mode is marginal. At `c_s^2<0` it is imaginary. At `W<0` the kinetic term has the wrong sign.

### 10. Are all of these properties correctly distinguished?

Phase 9 distinguishes the energy conditions from the causal bound and states that the bound is a matter-block condition. Phase 10 confirms that distinction. The remaining ambiguity is the word "causal": it should always be read as "reduced matter-block hyperbolic and subluminal", not "full spacetime causal".

## 3. Closed turning point

At a closed turn, `y=rho_eff/rho=1-x`. The causal bound requires

```text
y >= 1-w*(1+w)/2,
```

while positive acceleration requires

```text
y < 1-(1+3w)/4.
```

The ranges are separated by the same positive gap for `0<=w<1`.

For the Phase 4 parameters, the lower turn has `x=0.9952`, `c_s^2=2.353`, and positive acceleration; the upper turn has `x=0.0048` and is causal but decelerating. No turn is both.

## 4. Contraction argument

Along the no-production closure,

```text
x proportional to a^(-3*(1-w)).
```

For `0<=w<1`, `x` increases as `a` decreases. A contracting model that is causal must leave the causal domain before reaching the acceleration threshold. This is independent of the exact bounce radius.

## 5. Is the incompatibility genuine?

Yes, under the declared reduced assumptions:

* same raw `rho` and `q`;
* same comoving frame;
* same barotropic closure;
* `q proportional to n_f^2`;
* `0<=w<1`.

It is not a theorem for all Einstein–Cartan matter, all spin tensors, all averaging laws, or all equations of state.

## 6. Findings

**CONFIRMED**

* The causal and acceleration intervals are disjoint for `0<=w<1`.
* The historical flat trajectory crosses the causal bound long before its turn.
* The closed lower turn has `x>=1/2`.
* At the threshold, `c_s^2=-(1+2w)`.
* At the flat turn, `c_s^2=w+2`.

**CONFIRMED WITH QUALIFICATIONS**

* The incompatibility applies to the reduced matter block.
* Numerical integrability does not establish physical admissibility.

**UNRESOLVED**

* The full EC characteristic structure.
* Whether a different, well-motivated spin closure could restore hyperbolicity.

## 7. Verdict

The Phase 4/3 homogeneous bounce does **not** survive the Phase 9 causal restriction. It is a formal turning point of the reduced ODE, not a causal matter solution. The Phase 9 restriction is correctly derived for its declared block, but it is not a complete Einstein–Cartan causality theorem.
