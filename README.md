# PulseFit

PulseFit is a simple and customizable workout timer application built with Python and CustomTkinter.

The goal of this project is to create a lightweight desktop fitness timer that allows users to configure workout durations, preparation time, and reusable presets.

## Current Status

🚧 **Development in progress**

The project is currently focused on building the core timer functionality and user interface as part of the first project for Boot.dev's backend course. 



## Features

### Implemented
✅ Workout timer
✅ Count up system
✅ Get Ready countdown
✅ GUI with CustomTkinter

### In Progress
🚧 Routine creator
🚧 JSON persistence
🚧 Exercise sequences
🎵 Custom sounds
📊 Workout history

### Planned Future

📱 Mobile version

## Project Structure

```
app/
├── models/
│   ├── exercise.py
│   ├── routine.py
│   └── workout.py
│
├── services/
│   ├── timer.py
│   ├── storage.py
│   └── workout_engine.py
│
├── ui/
│   ├── main_window.py
│   ├── top_frame.py
│   ├── bottom_frame.py
│   └── routine_editor.py
│
└── utils/
    └── sounds.py
```

## Technologies

* Python 3.12
* CustomTkinter
* Pytest
* JSON (planned for data persistence)

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/pulsefit.git
```

Move into the project folder:

```bash
cd pulsefit
```

Create a virtual environment:

```bash
python3 -m venv venv
```

Activate it:

Linux / WSL:

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
python main.py
```

## Development Goals

This project is being developed as a learning project focused on:

* Python application architecture
* GUI development
* Event-driven programming
* Software organization
* Testing
* Project documentation

## License

This project is currently for educational and personal development purposes.

```
```
