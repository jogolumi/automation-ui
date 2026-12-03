"""Prueba contratos, aislamiento, composición y propagación de errores del núcleo."""

from contextlib import contextmanager
from dataclasses import dataclass, field
import subprocess
import sys

import pytest

from screenplay import Actor, Question, Task
from screenplay.exceptions import AbilityAlreadyAssignedError, MissingAbilityError

pytestmark = pytest.mark.screenplay


@dataclass
class Memory:
    values: list[str] = field(default_factory=list)


@dataclass(frozen=True)
class Record:
    value: str = field(repr=False)

    def perform_as(self, actor: Actor) -> None:
        actor.ability_to(Memory).values.append(self.value)


class RecordSequence:
    def perform_as(self, actor: Actor) -> None:
        actor.attempts_to(Record("primero"), Record("segundo"))


class RememberedValues:
    def answered_by(self, actor: Actor) -> tuple[str, ...]:
        return tuple(actor.ability_to(Memory).values)


def test_actor_returns_the_assigned_ability():
    memory = Memory()
    actor = Actor("Analista QA")
    assert actor.who_can(memory) is actor
    assert actor.ability_to(Memory) is memory


def test_missing_ability_has_an_actionable_error():
    with pytest.raises(MissingAbilityError, match="Analista QA.*Memory.*who_can"):
        Actor("Analista QA").ability_to(Memory)


def test_actors_do_not_share_abilities_or_state():
    first = Actor("Primero").who_can(Memory())
    second = Actor("Segundo").who_can(Memory())
    first.attempts_to(Record("solo del primero"))
    assert second.asks_for(RememberedValues()) == ()
    with pytest.raises(MissingAbilityError):
        Actor("Sin capacidad").ability_to(Memory)


def test_duplicate_assignment_preserves_the_original_ability():
    original = Memory()
    actor = Actor("Analista QA").who_can(original)
    with pytest.raises(AbilityAlreadyAssignedError, match="Memory"):
        actor.who_can(Memory())
    assert actor.ability_to(Memory) is original


def test_duplicate_batch_does_not_partially_assign_abilities():
    actor = Actor("Analista QA")
    with pytest.raises(AbilityAlreadyAssignedError):
        actor.who_can(Memory(), Memory())
    with pytest.raises(MissingAbilityError):
        actor.ability_to(Memory)


def test_task_composes_actions_and_question_returns_a_typed_answer():
    actor = Actor("Analista QA").who_can(Memory())
    task: Task = RecordSequence()
    question: Question[tuple[str, ...]] = RememberedValues()
    assert actor.attempts_to(task, Record("tercero")) is actor
    assert actor.asks_for(question) == ("primero", "segundo", "tercero")


def test_action_failure_preserves_the_exception_and_stops_the_sequence():
    failure = RuntimeError("Fallo técnico sintético")

    class Fail:
        def perform_as(self, actor: Actor) -> None:
            raise failure

    actor = Actor("Analista QA").who_can(Memory())
    with pytest.raises(RuntimeError) as captured:
        actor.attempts_to(Record("antes"), Fail(), Record("después"))
    assert captured.value is failure
    assert actor.asks_for(RememberedValues()) == ("antes",)


def test_question_failure_preserves_the_original_exception():
    failure = AssertionError("Estado esperado no alcanzado")

    class FailQuestion:
        def answered_by(self, actor: Actor) -> bool:
            raise failure

    with pytest.raises(AssertionError) as captured:
        Actor("Analista QA").asks_for(FailQuestion())
    assert captured.value is failure


def test_reporter_observes_nested_steps_without_serializing_arguments():
    events = []

    @contextmanager
    def record_step(name):
        events.append(("inicio", name))
        yield
        events.append(("fin", name))

    actor = Actor("Analista QA", report_step=record_step).who_can(Memory())
    actor.attempts_to(RecordSequence(), Record("MARCADOR_SINTETICO_PRIVADO"))
    actor.asks_for(RememberedValues())
    assert events[:4] == [
        ("inicio", "Acción: RecordSequence"),
        ("inicio", "Acción: Record"),
        ("fin", "Acción: Record"),
        ("inicio", "Acción: Record"),
    ]
    assert events[-2:] == [
        ("inicio", "Consulta: RememberedValues"),
        ("fin", "Consulta: RememberedValues"),
    ]
    assert "MARCADOR_SINTETICO_PRIVADO" not in str(events)


def test_core_import_does_not_load_playwright_or_allure():
    result = subprocess.run(
        [sys.executable, "-c",
         "import sys; import screenplay; "
         "assert 'allure' not in sys.modules; assert 'playwright' not in sys.modules"],
        check=False, capture_output=True, text=True,
    )
    assert result.returncode == 0, result.stderr
