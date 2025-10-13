# Tron Light Cycle Game

This repository contains a simple 2D Tron-style light cycle game written in Python with [Pygame](https://www.pygame.org/).

## Features

- Two-player gameplay on the same keyboard.
- Player 1 controls with the `A` (turn left) and `D` (turn right) keys.
- Player 2 controls with the left and right arrow keys.
- Continuous movement with trail-based collision detection.
- Simple restart option after a round ends.

## Requirements

The game targets offline desktop environments such as Oracle VirtualBox VMs. Install Python 3.9+ inside the VM and the single dependency listed below.

```
pip install -r requirements.txt
```

## Running the Game

Inside the repository directory, execute:

```
python tron.py
```

The window opens at 800×600 pixels. The light cycles automatically move forward; press your assigned left/right keys to steer. A round ends when a cycle crashes into a wall or trail. Press `R` to start a new round or `ESC` to quit.

## Troubleshooting

- If the window does not appear, ensure that the VM has graphics support and that you are not running in a headless mode.
- Sound is not required; no audio output is generated.

Enjoy riding the light trails!
