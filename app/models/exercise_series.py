from dataclasses import dataclass


@dataclass
class ExerciseSeries:
    name: str

    get_ready_duration: int
    workout_duration: int
    rest_duration: int

    repetitions: int