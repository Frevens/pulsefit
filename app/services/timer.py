from typing import Callable, Optional


class Timer:
    """A simple tick-based clock.

    The Timer is responsible for marking the passage of real time: every
    ``interval_ms`` milliseconds (default 1 second) it increments its own
    ``elapsed_seconds`` counter and reports it to whoever is listening via
    the ``callback``. It knows nothing about workouts, sets, or countdowns —
    that logic lives in ``WorkoutEngine``. The Timer only guarantees that,
    while running and not paused, one second of wall-clock time corresponds
    to exactly one increment of ``elapsed_seconds``.
    """

    def __init__(self):
        self._job_id = None
        self._root = None
        self._callback: Optional[Callable[[int], None]] = None
        self._interval_ms = 1000

        self.running = False
        self.paused = False
        self.elapsed_seconds = 0

    def start(
        self,
        root,
        callback: Callable[[int], None],
        interval_ms: int = 1000,
    ) -> None:
        """Starts the timer from zero and begins marking time."""

        self.cancel()

        self._root = root
        self._callback = callback
        self._interval_ms = interval_ms

        self.running = True
        self.paused = False
        self.elapsed_seconds = 0

        self._schedule()

    def pause(self) -> None:
        """Pauses the timer. Time stops being marked until resumed."""

        if self.running:
            self.paused = True

    def resume(self) -> None:
        """Resumes marking time from where it was paused."""

        if self.running:
            self.paused = False

    def cancel(self) -> None:
        """Stops the timer and resets the elapsed time back to zero."""

        self.running = False
        self.paused = False
        self.elapsed_seconds = 0

        if self._job_id is not None and self._root is not None:
            self._root.after_cancel(self._job_id)

        self._job_id = None

    def _schedule(self) -> None:
        if not self.running:
            return

        self._job_id = self._root.after(
            self._interval_ms,
            self._tick,
        )

    def _tick(self) -> None:
        if not self.running:
            return

        if self.paused:
            self._schedule()
            return

        self.elapsed_seconds += 1

        # Schedule the next tick *before* invoking the callback. The callback
        # may restart the timer (the workout engine does exactly that on every
        # phase change); scheduling afterwards would leave two independent
        # tick chains running, making the clock advance twice as fast.
        self._schedule()
        self._callback(self.elapsed_seconds)
