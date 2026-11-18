"""API pública del núcleo Screenplay, independiente del motor y la reportería."""

from screenplay.actor import Actor
from screenplay.contracts import Interaction, Question, Task

__all__ = ["Actor", "Interaction", "Question", "Task"]
