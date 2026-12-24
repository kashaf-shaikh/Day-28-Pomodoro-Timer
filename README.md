# Day 28 – Pomodoro Timer

## Overview

This project is a Pomodoro Timer desktop application built using Python's Tkinter library.

The Pomodoro Technique is a time-management method that divides work into focused sessions followed by short or long breaks.

This application automatically manages work sessions and breaks using a countdown timer.

It includes a Start button, Reset button, timer display, and checkmarks to track completed work sessions.

## Features

- 25-minute work sessions.
- 5-minute short breaks.
- 20-minute long breaks.
- Automatic countdown timer.
- Automatically switches between work and break sessions.
- Start and Reset buttons.
- Displays completed work sessions using checkmarks.
- Graphical interface with a tomato image.

## Pomodoro Cycle

The application follows this sequence:

| Session | Duration |
|---|---:|
| Work Session 1 | 25 minutes |
| Short Break | 5 minutes |
| Work Session 2 | 25 minutes |
| Short Break | 5 minutes |
| Work Session 3 | 25 minutes |
| Short Break | 5 minutes |
| Work Session 4 | 25 minutes |
| Long Break | 20 minutes |

After four work sessions, the application starts a long break.

## Project Structure

```text
Day-28-Pomodoro-Timer/
│
├── main.py
└── tomato.png
```

## How the Project Works

### 1. Constants and Variables

The project uses constants to store timer durations and colors.

```python
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer = None
```

- `WORK_MIN` stores the work session duration.
- `SHORT_BREAK_MIN` stores the short break duration.
- `LONG_BREAK_MIN` stores the long break duration.
- `reps` tracks the number of sessions.
- `timer` stores the scheduled timer callback identifier.

### 2. Reset Timer

The `reset_timer()` function resets the application to its initial state.

Responsibilities:

- Cancels the scheduled countdown.
- Resets the timer display to `00:00`.
- Changes the heading back to `Timer`.
- Clears completed session checkmarks.
- Resets the repetition counter to zero.

### 3. Start Timer

The `start_timer()` function controls which session should run next.

It increases the repetition counter and calculates the duration in seconds.

The program uses conditional statements and the modulo operator (`%`) to identify the session.

| Condition | Session |
|---|---|
| `reps % 8 == 0` | Long Break |
| `reps % 2 == 0` | Short Break |
| Otherwise | Work Session |

This logic automatically switches between work sessions and breaks.

### 4. Countdown Mechanism

The `count_down()` function manages the timer.

```python
count_min = floor(count / 60)
count_sec = count % 60
```

- `floor()` calculates the whole number of minutes.
- `%` calculates the remaining seconds.

The timer display is updated using:

```python
canvas.itemconfig(my_timer, text=f"{count_min}:{count_sec}")
```

The application uses Tkinter's `after()` method to schedule the next countdown update.

```python
timer = window.after(1000, count_down, count - 1)
```

This schedules the function to execute again after 1000 milliseconds (one second).

Unlike `time.sleep()`, `after()` does not block the Tkinter event loop while waiting.

### 5. Automatic Session Switching

When the countdown reaches zero, the program calls:

```python
start_timer()
```

This starts the next work or break session automatically.

The application also calculates completed work sessions and displays checkmarks.

```python
work_session = floor(reps / 2)

for _ in range(work_session):
    marks += "✔"
```

### 6. Tkinter GUI Setup

The application uses several Tkinter widgets:

| Widget | Purpose |
|---|---|
| `Tk()` | Creates the main window. |
| `Canvas` | Displays the tomato image and countdown. |
| `Label` | Displays session information and checkmarks. |
| `Button` | Creates Start and Reset buttons. |
| `PhotoImage()` | Loads the tomato image. |

The `grid()` geometry manager arranges the widgets in rows and columns.

### 7. Mainloop

```python
window.mainloop()
```

Keeps the application running and handles user interactions, button clicks, and scheduled timer callbacks.

## Python Concepts Used

- Tkinter GUI Programming
- Functions
- Global Variables
- Constants
- Conditional Statements
- Modulo Operator (`%`)
- Mathematical Operations
- `floor()` Function
- Recursion
- Timer Scheduling
- `window.after()`
- `window.after_cancel()`
- Canvas Widget
- Label and Button Widgets
- Image Handling (`PhotoImage`)
- Grid Geometry Manager
- Event Loop

## Technologies Used

- Python 3
- Tkinter
- VS Code

Tkinter is included with most standard Python installations, so a separate pip installation is generally not required.

## How to Run

1. Clone this repository:

```bash
git clone YOUR_REPOSITORY_URL
```

2. Open the project folder:

```bash
cd Day-28-Pomodoro-Timer
```

3. Run the main file:

```bash
python main.py
```

4. Click the Start button to begin the Pomodoro timer.

5. Use the Reset button to reset the timer.

## What I Learned

Through this project, I learned how to build a functional desktop timer application using Python Tkinter.

I understood how to schedule repeated function calls using the `after()` method, manage countdowns, and switch between different timer sessions using conditions and the modulo operator.

I also learned how to update Canvas elements dynamically and use global variables to maintain timer state.

---

**Day 28 of 100 Days of Code – Python Bootcamp**