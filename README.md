# Shape Catcher (OpenGL + Pygame)

A small arcade game built with Pygame and PyOpenGL.
Catch falling shapes to score points, avoid misses, and survive special hazards.

## Requirements

- Python 3.10+
- Windows, macOS, or Linux (this project was validated on Windows)

## Install

From the project folder:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install pygame-ce PyOpenGL PyOpenGL_accelerate numpy
```

Notes:
- `pygame-ce` is used for modern Python compatibility (including Python 3.14).
- If PowerShell blocks activation, you can still run with the full Python path from `.venv`.

## Run

```powershell
.\.venv\Scripts\python.exe .\PROJECT.py
```

## Controls

- Left Arrow: move catcher left
- Right Arrow: move catcher right
- P: pause or resume
- ESC:
  - while paused: quit to desktop
  - while playing: pause the game
- SPACE: restart after game over

## Gameplay

- Catch regular shapes to increase score.
- Reach the score target to level up.
- Missing shapes costs lives.
- Hearts restore lives.
- Spikes reduce lives.

## Project Structure

- `PROJECT.py`: main game script
- `super.jpg`: background image
- `catch.wav`: shape catch sound
- `Gain Life.wav`: extra life sound
- `Game Over 2.wav`: game over sound
- `New Level.wav`: level up sound
- `Miss.wav`: miss sound
- `Spike.wav`: spike hit sound

## Troubleshooting

- `ModuleNotFoundError: No module named 'pygame'`
  - Install dependencies from the `Install` section.
  - Ensure you are using the `.venv` interpreter when running.

- No sound plays
  - Check your system audio output.
  - Confirm `.wav` files are in the same folder as `PROJECT.py`.

- OpenGL window does not open
  - Update graphics drivers.
  - Try running outside remote desktop or VM if OpenGL is limited.
