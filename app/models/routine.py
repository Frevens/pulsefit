from dataclasses import dataclass, field

from app.models.exercise_series import ExerciseSeries


@dataclass
class Routine:
    name: str
    recovery_duration: int
    series: list[ExerciseSeries] = field(default_factory=list)