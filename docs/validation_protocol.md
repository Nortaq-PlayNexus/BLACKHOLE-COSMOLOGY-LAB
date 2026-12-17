# Validation protocol

Every run records:

1. solver success/status/message;
2. finite-value and scale-factor boundary checks;
3. continuity residual;
4. model constraint residual;
5. dimensional checks;
6. bounce-event checks when applicable;
7. tolerance and maximum-step convergence tests.

`PASS` is a numerical classification only. A physical hypothesis requires
additional model completeness and observational analysis.
