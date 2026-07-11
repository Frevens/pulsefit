from app.models.workout_state import WorkoutState

from app.models.routine import Routine


class WorkoutEngine:
    def __init__(self, routine: Routine):
        self.routine = routine

        self.current_step_index = 0
        self.current_set = 1

        self.current_state = WorkoutState.GET_READY
        self.elapsed_seconds = 0

        self.is_running = False
        self.is_paused = False
        self.is_finished = False
        self._state_before_pause = None

    @property
    def current_step(self):
        return self.routine.steps[self.current_step_index]

    @property
    def current_exercise(self):
        return self.current_step.exercise

    # -----------------------
    # Lifecycle
    # -----------------------
    def start(self):
        """Starts a workout."""
        self.is_running = True
        self.is_paused = False
        self.is_finished = False
        self.elapsed_seconds = 0
        self.current_state = WorkoutState.GET_READY
        self._state_before_pause = None

    def pause(self):
        """Pauses the workout."""
        if self.is_running and not self.is_paused:
            self.is_running = False
            self.is_paused = True
            self._state_before_pause = self.current_state
            self.current_state = WorkoutState.PAUSED

    def resume(self):
        """Resumes the workout."""
        if self.is_paused:
            self.is_running = True
            self.is_paused = False
            self.current_state = self._state_before_pause or self.current_state
            self._state_before_pause = None

    def cancel(self):
        """Stops the workout and resets the session."""
        self.is_running = False
        self.is_paused = False
        self.is_finished = True
        self.current_state = WorkoutState.FINISHED

    def reset(self):
        """Returns the engine to its initial state."""
        self.current_step_index = 0
        self.current_set = 1
        self.current_state = WorkoutState.GET_READY
        self.elapsed_seconds = 0
        self.is_running = False
        self.is_paused = False
        self.is_finished = False
        self._state_before_pause = None

    def finish(self):
        """Ends the workout."""
        self.is_running = False
        self.is_paused = False
        self.is_finished = True
        self.current_state = WorkoutState.FINISHED

    # -----------------------
    # Engine
    # -----------------------
    def tick(self):
        """Called once per second by TimerService."""
        if not self.is_running or self.is_finished:
            return

        self.elapsed_seconds += 1

        if self.current_state == WorkoutState.GET_READY:
            if self.elapsed_seconds >= self.current_exercise.get_ready_duration:
                self.elapsed_seconds = 0
                self.current_state = WorkoutState.WORKOUT
            return

        if self.current_state == WorkoutState.WORKOUT:
            if self.elapsed_seconds >= self.current_exercise.workout_duration:
                self.elapsed_seconds = 0
                if self.current_set < self.current_exercise.sets:
                    self.current_state = WorkoutState.REST
                else:
                    self.advance_step()
            return

        if self.current_state == WorkoutState.REST:
            if self.elapsed_seconds >= self.current_exercise.rest_duration:
                self.elapsed_seconds = 0
                if self.current_set >= self.current_exercise.sets:
                    self.advance_step()
                else:
                    self.current_set += 1
                    self.current_state = WorkoutState.GET_READY

    def advance_state(self):
        """Changes GET_READY -> WORKOUT -> REST -> TRANSITION."""
        if self.current_state == WorkoutState.GET_READY:
            self.current_state = WorkoutState.WORKOUT
        elif self.current_state == WorkoutState.WORKOUT:
            self.current_state = WorkoutState.REST
        elif self.current_state == WorkoutState.REST:
            self.current_state = WorkoutState.TRANSITION
        else:
            self.current_state = WorkoutState.WORKOUT

    def advance_set(self):
        """Advances to the next set."""
        self.current_set += 1
        self.elapsed_seconds = 0
        self.current_state = WorkoutState.WORKOUT

    def advance_step(self):
        """Advances to the next exercise."""
        self.current_step_index += 1
        self.current_set = 1
        self.elapsed_seconds = 0
        if self.current_step_index >= len(self.routine.steps):
            self.finish()
        else:
            self.current_state = WorkoutState.GET_READY

    # -----------------------
    # Query methods
    # -----------------------
    def get_current_duration(self):
        """Returns the duration of the current state."""
        if self.current_state == WorkoutState.GET_READY:
            return self.current_exercise.get_ready_duration
        if self.current_state == WorkoutState.WORKOUT:
            return self.current_exercise.workout_duration
        if self.current_state == WorkoutState.REST:
            return self.current_exercise.rest_duration
        if self.current_state == WorkoutState.TRANSITION:
            return self.current_step.transition_duration
        return 0

    def get_progress(self):
        """Returns the current progress percentage."""
        total = self.get_current_duration()
        if total <= 0:
            return 0
        return min(100, int((self.elapsed_seconds / total) * 100))

    def get_title(self):
        """Returns the current exercise name."""
        return self.current_exercise.name