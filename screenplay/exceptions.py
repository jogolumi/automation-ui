"""Errores de configuración del actor, sin incluir datos de las capacidades."""


class MissingAbilityError(LookupError):
    """El actor no dispone del tipo concreto de capacidad solicitado."""


class AbilityAlreadyAssignedError(ValueError):
    """Se intentó sustituir una capacidad ya asignada al actor."""
