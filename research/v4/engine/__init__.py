"""Isolated numerical engine for the Phase 4 homogeneous EC interior."""

from .model import (
    InitialState,
    MatterParameters,
    SourcePoint,
    HomogeneousECModel,
    constraint_velocity,
)
from .integrator import (
    CLASS_CONFIRMED_BOUNCE,
    CLASS_FLOOR,
    CLASS_INCONSISTENT,
    CLASS_LOCAL_BOUNCE,
    IntegrationOptions,
    SimulationResult,
    integrate,
    compare_solvers,
    confirm_bounce,
)
from .geometry import (
    GeometrySnapshot,
    areal_radius,
    proper_radial_distance,
    spatial_scalar_curvature,
    misner_sharp_mass,
    null_expansions,
    snapshot,
)

__all__ = [
    "InitialState",
    "MatterParameters",
    "SourcePoint",
    "HomogeneousECModel",
    "constraint_velocity",
    "IntegrationOptions",
    "SimulationResult",
    "CLASS_CONFIRMED_BOUNCE",
    "CLASS_FLOOR",
    "CLASS_INCONSISTENT",
    "CLASS_LOCAL_BOUNCE",
    "integrate",
    "compare_solvers",
    "confirm_bounce",
    "GeometrySnapshot",
    "areal_radius",
    "proper_radial_distance",
    "spatial_scalar_curvature",
    "misner_sharp_mass",
    "null_expansions",
    "snapshot",
]
