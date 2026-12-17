"""Constants used by the normalized geometrized-unit engine.

The default engine sets ``G = c = 1``. This file centralizes the convention so
that a future SI conversion layer cannot accidentally change one equation
without changing the others.
"""

from __future__ import annotations

from math import pi

APPLICATION_NAME = "BLACKHOLE COSMOLOGY LAB"
APPLICATION_VERSION = "1.0.0"

G = 1.0
C = 1.0
KAPPA = 8.0 * pi * G / C**4
H_BAR = 1.0


def source_spin_alpha(kappa: float = KAPPA) -> float:
    """Return the source-derived ``alpha = kappa*(hbar*c)^2/32``.

    Cubero & Popławski and Popławski define
    ``s² = (hbar*c*n_f)²/8`` and subtract ``kappa*s²/4`` from both
    density and pressure. This function exposes that coefficient rather than
    allowing a second, incompatible spin convention to be introduced.
    """

    return kappa * (H_BAR * C) ** 2 / 32.0
