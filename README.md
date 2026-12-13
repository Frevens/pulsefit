# PulseFit

> **A no-nonsense interval timer for your desktop.**
> Get ready, work, rest — on repeat.

[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![Status: in development](https://img.shields.io/badge/status-in%20development-yellow.svg)](#current-status)

PulseFit is a lightweight desktop interval timer for workouts, built with Python and CustomTkinter.
Configure a get-ready countdown, a workout duration, a rest period, and the number of sets — then let the app call the phases while you focus on training. Exercises can be saved as reusable JSON presets.

## Screenshots

<p align="center">
  <img src="screenshots/start.png" alt="PulseFit main window with an empty exercise form" width="45%">
  <img src="screenshots/Exercise.png" alt="PulseFit with a saved burpees exercise loaded" width="45%">
</p>

*Empty form · Saved exercise loaded from a JSON preset*

## How It Works

Each exercise runs through a simple set of phases:

| Phase | Counts | When |
| --- | --- | --- |
| **Get Ready** | down | once, before the first set |
| **Workout** | up | during every set |
| **Rest** | down | between sets (skipped after the last one) |
| **Done** | — | when all sets are finished |

`GET READY → WORKOUT 1 → REST → WORKOUT 2 → REST → … → WORKOUT N → DONE`

## Saving and Loading Exercises

There is no "New Exercise" button — an exercise is just the form in the bottom panel, and saving it creates the preset.

**To save an exercise:**

1. Fill in every field: **Name**, **Workout Duration**, **Get Ready**, **Rest**, and **Sets**.
2. Click **Save**.
3. The preset is written to `app/data/<name>.json`, appears in the exercise dropdown, and is selected there.

**To load one:** pick a preset in the dropdown and click **Load**. The form is filled with the stored values and the clock is set to that workout duration.

Field rules:

| Field | Unit | Allowed range |
| --- | --- | --- |
| Name | text | required |
| Get Ready | seconds | 5–20 |
| Workout Duration | seconds | 1–3600 |
| Rest | seconds | 0–600 |
| Sets | count | 1–999 |

Notes:

- Empty or out-of-range fields are outlined in red and nothing is saved. The allowed ranges live in [`app/models/constants.py`](app/models/constants.py).
- The dropdown lists the file name, which is the name slugified: `Push Ups` is stored and listed as `push_ups`.
- Saving a name that already exists overwrites that preset.
- `app/data/` is gitignored, so presets stay local to your machine.

## Current Status

🚧 **Development in progress**

The project currently covers the core timer loop, exercise presets (JSON), and the desktop UI. It is part of the first project for Boot.dev's backend course.

## Features

| Feature | Status |
| --- | --- |
| Configurable get-ready, workout, and rest timers | ✅ Done |
| Number of sets with live `Set X/N` progress | ✅ Done |
| Get-ready countdown before the first set | ✅ Done |
| Workout count-up per set | ✅ Done |
| Rest countdown between sets | ✅ Done |
| Start / pause / resume / cancel controls | ✅ Done |
| Save and load exercises as JSON presets | ✅ Done |
| Dark CustomTkinter interface | ✅ Done |
| Routine creator — build routines that run **sequentially** (all sets per exercise) or **interleaved** (one set of each per round), as chosen by the user | 💡 Planned |
| Custom sounds | 💡 Planned |
| Workout history | 💡 Planned |
| Mobile version | 💡 Planned |

## Project Structure

```text
pulsefit/
├── app/
│   ├── models/
│   │   ├── constants.py        # validation ranges for timers and sets
│   │   └── exercise.py         # Exercise dataclass
│   ├── services/
│   │   ├── exercise_engine.py  # workout phases, validation, JSON save/load
│   │   └── timer.py            # second-by-second timer
│   ├── ui/
│   │   ├── main_window.py      # application window
│   │   ├── top_frame.py        # clock, phase label, set progress
│   │   └── bottom_frame.py     # controls, form, save/load
│   └── data/                   # saved exercises (JSON, gitignored)
├── tests/                      # pytest test suite
├── main.py                     # application entry point
├── pytest.ini
└── requirements.txt
```

## Technologies

* Python 3.12
* CustomTkinter 6.0
* JSON for exercise persistence
* Pytest for testing
* Ruff and Black for linting and formatting

## Installation

**Prerequisites:** Python 3.12 or newer.

Clone the repository and move into the project folder:

```bash
git clone https://github.com/Frevens/pulsefit.git
cd pulsefit
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it on Linux, macOS, or WSL:

```bash
source venv/bin/activate
```

On Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Testing

PulseFit uses [pytest](https://pytest.org/) for its test suite. Run it from the project root:

```bash
pytest
```

Useful variations:

```bash
pytest -q                    # quieter output
pytest tests/test_timer.py   # run a single file
pytest -k "rest"             # run tests matching a name
```

| Test file | Covers |
| --- | --- |
| `test_timer.py` | One tick per second, pause/resume, cancel, and restart safety |
| `test_workout_engine.py` | Phase order, timing, skipped zero-length phases, pause/cancel, and `on_finish` |
| `test_exercise_validation.py` | Valid input, out-of-range values, boundaries, and required names |
| `test_exercise_storage.py` | Slugified filenames, save/load roundtrip, missing files, and `HH:MM:SS` formatting |

Test discovery is configured in `pytest.ini`.

## Development Goals

This project is being developed as a learning project focused on:

* Python application architecture
* GUI development
* Event-driven programming
* Software organization
* Testing
* Project documentation

## Contributing

This is a personal learning project, and the code is not licensed for reuse (see [License](#license)).

- **Found a bug?** Open an issue with the steps to reproduce it and your Python version.
- **Have an idea?** Suggestions are welcome in the issues.
- **Pull requests:** Please open an issue first — I'm not accepting code contributions by default.

## Acknowledgments

- [Boot.dev](https://www.boot.dev/) — this project started as the first assignment of its backend course.
- [CustomTkinter](https://customtkinter.tomschimansky.com/) — the widget set behind the UI.

## License

© 2026 Frevens. All rights reserved.

This repository is shared for viewing only. No permission is granted to use, copy, modify, or distribute the code without prior written permission.
