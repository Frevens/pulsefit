from enum import Enum, auto


class WorkoutState(Enum):
    GET_READY = auto()
    WORKOUT = auto()
    REST = auto()
    TRANSITION = auto()
    PAUSED = auto()
    FINISHED = auto()