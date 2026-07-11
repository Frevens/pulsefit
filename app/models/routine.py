from dataclasses import dataclass, field

from app.models.routine_step import RoutineStep


@dataclass
class Routine:
    name: str

    steps: list[RoutineStep] = field(default_factory=list)