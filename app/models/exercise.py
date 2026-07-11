from dataclasses import dataclass


@dataclass
class Exercise:
    name: str

    get_ready_duration: int
    workout_duration: int
    rest_duration: int

    sets: int