from dataclasses import dataclass

from app.models.exercise import Exercise


@dataclass
class RoutineStep:
    exercise: Exercise

    transition_duration: int