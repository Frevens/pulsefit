from typing import Callable, Optional


class Timer:
    def __init__(self):
        self._job_id = None
        self._root = None
        self._callback = None
        self._interval_ms = 1000

        self.running = False
        self.paused = False

    def start(
        self,
        root,
        callback: Callable[[], None],
        interval_ms: int = 1000
    ) -> None:
        """Starts the timer."""

        self.cancel()

        self._root = root
        self._callback = callback
        self._interval_ms = interval_ms

        self.running = True
        self.paused = False

        self._schedule()

    def pause(self) -> None:
        """Pauses the timer."""

        if self.running:
            self.paused = True

    def resume(self) -> None:
        """Resumes the timer."""

        if self.running:
            self.paused = False

    def cancel(self) -> None:
        """Stops the timer."""

        self.running = False
        self.paused = False

        if self._job_id is not None and self._root is not None:
            self._root.after_cancel(self._job_id)

        self._job_id = None

    def _schedule(self) -> None:
        if not self.running:
            return

        self._job_id = self._root.after(
            self._interval_ms,
            self._tick
        )

    def _tick(self) -> None:
        if not self.running:
            return

        if not self.paused:
            self._callback()

        self._schedule()