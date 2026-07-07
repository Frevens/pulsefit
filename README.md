# PulseFit

PulseFit is a simple and customizable workout timer application built with Python and CustomTkinter.

The goal of this project is to create a lightweight desktop fitness timer that allows users to configure workout durations, preparation time, and reusable presets.

## Current Status

🚧 **Development in progress**

The project is currently focused on building the core timer functionality and user interface as part of the first project for Boot.dev's backend course. 


## Features

### Current

* [x] Custom graphical interface using CustomTkinter
* [x] Configurable workout duration
* [x] Timer count-up system
* [x] Preparation time option
* [ ] Sound notifications
* [ ] Completion animation
* [ ] Preset workouts
* [ ] Save and load configurations

## Planned Features

* Create and save custom workout presets
* Multiple workout intervals
* Rest periods between exercises
* Sound customization
* Workout history
* Export/import configurations
* Mobile version in the future

## Project Structure

```
pulsefit/
│
├── app/
│   ├── services/
│   │   └── timer.py
│   │
│   └── ui/
│       └── main_window.py
│
├── tests/
│   └── test_timer.py
│
├── main.py
├── requirements.txt
└── README.md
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
