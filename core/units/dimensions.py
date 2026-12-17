"""Dimensions used by the default ``G=c=1`` convention.

Only a deliberately small algebra is needed for the equations implemented in
version 1.0. A dimension is represented as a power of length because time,
mass, and energy are reduced to length by ``c=G=1``.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Dimension:
    """A physical dimension represented by a length exponent."""

    length_power: int

    def __mul__(self, other: "Dimension") -> "Dimension":
        return Dimension(self.length_power + other.length_power)

    def __truediv__(self, other: "Dimension") -> "Dimension":
        return Dimension(self.length_power - other.length_power)

    def __pow__(self, exponent: int) -> "Dimension":
        return Dimension(self.length_power * exponent)


DIMENSIONLESS = Dimension(0)
LENGTH = Dimension(1)
H_RATE = Dimension(-1)
ACCELERATION = Dimension(-1)
DENSITY = Dimension(-2)
PRESSURE = Dimension(-2)


def assert_same_dimension(left: Dimension, right: Dimension, equation: str) -> None:
    """Raise ``ValueError`` when two sides of an equation differ in dimension."""

    if left != right:
        raise ValueError(
            f"Dimensional inconsistency in {equation}: "
            f"left={left.length_power}, right={right.length_power}"
        )
