# Phase 9 engine

`parameter_space.py` evaluates the reduced inequalities

```text
x = q/rho
W/rho = (1+w) - 2*x
c_s^2 = [w*(1+w) - 2*x] / [(1+w) - 2*x]
causal bound:  x <= w*(1+w)/2   (with W>0)
acceleration:  x > (1+3*w)/4
```

and the separate Dirac-branch expressions

```text
c_D^2 = w + 2*x_D
a_ddot/a = -(kappa/6)*rho*[(1+3w) + 2*x_D].
```

It writes `parameter_space.json` and `parameter_space.svg`. It does not
integrate any spacetime equations and does not import historical code.
