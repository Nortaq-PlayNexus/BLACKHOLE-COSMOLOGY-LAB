# Phase 13 — constraint and gauge analysis

## 1. Why naive reduction is invalid

A constraint `C(y)=0` can be:

* first class (gauge-generating);
* second class (removes a pair of variables);
* a physical restriction;
* an incomplete gauge choice.

Substituting `C=0` into one equation without propagating it can change the spectrum, remove a physical mode, or create a spurious one.

## 2. Controlled example

Take the Phase 12 zero-speed matrix

```text
M_t = I
M_x = [[0,0,0],
       [0,0,1],
       [0,0,0]].
```

It is not diagonalizable.

### Constraint removing the spin variable

Set `y3=0`. The reduced matrix on `(y1,y2)` is the zero 2x2 matrix: diagonalizable.

### Constraint removing the coupled acoustic variable

Set `y2=0`. The reduced matrix on `(y1,y3)` is the zero 2x2 matrix: diagonalizable.

### Constraint `y3=y2`

Naive substitution using `y2'=y3` gives `z'=z` for `z=y2=y3`, with eigenvalue `1`.
Propagating the constraint requires `y3'=0`, hence `z=0`; the consistent reduction is `z'=0`.
The naive and propagated spectra differ. This is recorded in the audit.

## 3. Gauge quotient

For

```text
J = [[0,1],[0,0]]
```

the kernel `span{(1,0)}` is invariant. Quotienting by it leaves a zero 1x1 matrix, which is diagonalizable. The same Jordan block can therefore look like a gauge artifact if the quotient is legitimate.

Matrix data alone cannot decide whether the quotient is legitimate. A constraint algebra or conserved charge is required.

## 4. Projection

The projection `P=diag(1,0,0)` maps the defective 3x3 example to a diagonal 3x3 matrix. A constraint projection can therefore remove the defect.

A different projection can retain it. The result depends on the physical constraint surface, not on the raw matrix.

## 5. Gauge/formulation sensitivity

The controlled examples show:

```text
unconstrained:                 defective
constraint removing spin:      diagonal
constraint removing acoustic:  diagonal
gauge quotient:                diagonal in the example
naive inconsistent reduction:  different spectrum
```

No general conclusion about the physical EC-Weyssenhoff system follows. A gauge-dependent counterexample must not be called a physical pathology.

## 6. Application to the full system

The full constraint algebra is not available because:

* the spin-current principal part is not closed;
* no gauge-fixed EC evolution system is selected;
* the junction and boundary data are unresolved.

The Phase 13 result is therefore formulation-dependent in the controlled class and **undecided** for the physical system.

## 7. Result

**CONDITIONAL.** Constraints and gauge quotients can remove the zero-speed Jordan block, but naive substitution can also change the spectrum incorrectly. The physical constraint character remains unresolved.
