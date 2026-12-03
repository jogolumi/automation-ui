"""Actor con capacidades propias y composición de acciones sin estado global."""

from contextlib import nullcontext
from typing import Self, TypeVar, cast

from screenplay.contracts import Performable, Question, StepReporter
from screenplay.exceptions import AbilityAlreadyAssignedError, MissingAbilityError

Ability = TypeVar("Ability")
Answer = TypeVar("Answer")


class Actor:
    def __init__(self, name: str, *, report_step: StepReporter | None = None) -> None:
        self.name = name
        self._abilities: dict[type, object] = {}
        self._report_step = report_step if report_step is not None else nullcontext

    def who_can(self, *abilities: object) -> Self:
        """Asigna por tipo concreto sin sustituir ni compartir capacidades implícitamente."""
        pending: dict[type, object] = {}
        for ability in abilities:
            ability_type = type(ability)
            if ability_type in self._abilities or ability_type in pending:
                raise AbilityAlreadyAssignedError(
                    f"El actor '{self.name}' ya dispone de {ability_type.__name__}"
                )
            pending[ability_type] = ability
        self._abilities.update(pending)
        return self

    def ability_to(self, ability_type: type[Ability]) -> Ability:
        """Obtiene la capacidad exacta o explica cuál falta."""
        try:
            return cast(Ability, self._abilities[ability_type])
        except KeyError:
            raise MissingAbilityError(
                f"El actor '{self.name}' necesita la capacidad {ability_type.__name__}; "
                "asígnala mediante who_can antes de ejecutar la acción"
            ) from None

    def attempts_to(self, *actions: Performable) -> Self:
        """Ejecuta en orden y conserva cualquier excepción original."""
        for action in actions:
            # Solo se registra el tipo: nunca valores, repr ni atributos de la acción.
            with self._report_step(f"Acción: {type(action).__name__}"):
                action.perform_as(self)
        return self

    def asks_for(self, question: Question[Answer]) -> Answer:
        """Consulta sin convertir el resultado ni ocultar errores."""
        with self._report_step(f"Consulta: {type(question).__name__}"):
            return question.answered_by(self)
