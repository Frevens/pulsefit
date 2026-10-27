from app.services.timer import Timer


def test_timer_ticks_once_per_second(fake_root):
    timer = Timer()
    ticks = []

    timer.start(fake_root, ticks.append)

    for expected in (1, 2, 3):
        fake_root.run_second()
        assert timer.elapsed_seconds == expected

    assert ticks == [1, 2, 3]
    assert fake_root.pending == 1


def test_timer_pause_stops_counting_and_resume_continues(fake_root):
    timer = Timer()
    ticks = []

    timer.start(fake_root, ticks.append)
    fake_root.run_second()

    timer.pause()
    fake_root.run_second()
    fake_root.run_second()

    assert timer.paused is True
    assert timer.elapsed_seconds == 1

    timer.resume()
    fake_root.run_second()

    assert timer.paused is False
    assert timer.elapsed_seconds == 2
    assert ticks == [1, 2]


def test_timer_cancel_stops_ticks_and_clears_elapsed_time(fake_root):
    timer = Timer()

    timer.start(fake_root, lambda seconds: None)
    assert fake_root.pending == 1

    timer.cancel()

    assert timer.running is False
    assert fake_root.pending == 0

    fake_root.run_second()
    assert timer.elapsed_seconds == 0


def test_timer_restarted_from_its_own_callback_keeps_a_single_tick_chain(fake_root):
    """Regression: phase changes used to schedule a second tick chain.

    The workout engine calls ``Timer.start()`` from inside the tick callback
    on every phase transition. The timer must still advance exactly one second
    per real second afterwards.
    """

    timer = Timer()
    ticks = []

    def on_tick(elapsed: int) -> None:
        ticks.append(elapsed)
        if elapsed == 2:
            timer.start(fake_root, on_tick)

    timer.start(fake_root, on_tick)

    for _ in range(4):
        fake_root.run_second()
        assert fake_root.pending == 1

    assert ticks == [1, 2, 1, 2]
