import pytest


class FakeRoot:
    """Deterministic stand-in for a Tk root's ``after``/``after_cancel`` API.

    Real Tk fires callbacks as wall-clock time passes. For tests we only need
    the ordering: jobs scheduled before a given "second" are all fired, and
    jobs they schedule are left for the next second. This is enough to detect
    duplicated tick chains, which is exactly what the timer tests check.
    """

    def __init__(self):
        self._jobs: dict[int, tuple] = {}
        self._next_job_id = 0

    def after(self, delay_ms, callback, *args):
        self._next_job_id += 1
        self._jobs[self._next_job_id] = (callback, args)
        return self._next_job_id

    def after_cancel(self, job_id):
        self._jobs.pop(job_id, None)

    @property
    def pending(self) -> int:
        return len(self._jobs)

    def run_second(self) -> None:
        """Fires every job that was pending when the second started."""
        jobs = list(self._jobs.values())
        self._jobs.clear()
        for callback, args in jobs:
            callback(*args)


@pytest.fixture
def fake_root():
    return FakeRoot()
