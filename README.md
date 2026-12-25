# Pomodoro Timer

This is a Pomodoro timer app I built with Python and Tkinter while learning how GUI timers work. It helps me study in focused sessions: 25 minutes of work, then a short 5-minute break, and a longer 20-minute break after four sessions.

The window shows a tomato image with the countdown on it, and the title changes to tell me if it is work time or break time. Each finished work session adds a check mark. There are Start and Reset buttons.

The interesting part for me was `window.after()`, which lets Tkinter call a function again after a delay — that is how the countdown ticks every second without freezing the window.

## How to run it

You need Python:

```
python main.py
```

One honest note: the code loads the tomato image from a `Pomodoro_counter-main` folder path, so you may need to adjust that path to point at `tomato.png` on your computer.

Fuad Tafese — github.com/fuad-tafese-dev
