from __future__ import annotations

from typing import Callable, Optional


_TIMER_IDS: dict[object, int] = {}


def normalize_seconds(value: object) -> int:
    try:
        return max(0, int(float(value)))
    except (TypeError, ValueError):
        return 0


def build_timer_sequence(limit_seconds: object, preparation_seconds: object = 0) -> list[int]:
    limit = normalize_seconds(limit_seconds)
    preparation = normalize_seconds(preparation_seconds)

    if preparation <= 0:
        return list(range(limit + 1))

    prep_sequence = list(range(preparation, -1, -1))
    main_sequence = list(range(limit + 1))
    return prep_sequence + main_sequence


def start_timer(limit_seconds: object, update_callback: Optional[Callable[[int], None]], root, interval_ms: int = 1000, preparation_seconds: object = 0) -> list[int]:
    sequence = build_timer_sequence(limit_seconds, preparation_seconds)

    if not sequence:
        return sequence

    cancel_timer(root)

    def tick(index: int = 0) -> None:
        if not is_timer_running(root):
            return

        if index >= len(sequence):
            _TIMER_IDS.pop(root, None)
            return

        if update_callback is not None:
            update_callback(sequence[index])

        if index + 1 < len(sequence):
            job_id = root.after(interval_ms, tick, index + 1)
            _TIMER_IDS[root] = job_id

    job_id = root.after(0, tick, 0)
    _TIMER_IDS[root] = job_id
    return sequence


def cancel_timer(root) -> None:
    job_id = _TIMER_IDS.pop(root, None)
    if job_id is not None and hasattr(root, "after_cancel"):
        root.after_cancel(job_id)


def is_timer_running(root) -> bool:
    return root in _TIMER_IDS