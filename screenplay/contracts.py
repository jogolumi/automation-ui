"""Contratos estructurales: las implementaciones no necesitan heredar de ellos."""

from collections.abc import Callable
from contextlib import AbstractContextManager
from typing import TYPE_CHECKING, Protocol, TypeAlias, TypeVar

if TYPE_CHECKING:
    from screenplay.actor import Actor


class Performable(Protocol):
    """Acción que puede ejecutar un actor."""

    def perform_as(self, actor: "Actor") -> None: ...


# Tareas e interacciones comparten contrato; se distinguen por su responsabilidad.
Interaction: TypeAlias = Performable
Task: TypeAlias = Performable

Answer = TypeVar("Answer", covariant=True)


class Question(Protocol[Answer]):
    """Consulta cuyo resultado conserva su tipo."""

    def answered_by(self, actor: "Actor") -> Answer: ...


StepReporter: TypeAlias = Callable[[str], AbstractContextManager[object]]
