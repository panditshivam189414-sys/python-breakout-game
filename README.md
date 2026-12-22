# Breakout (pygame-ce) — v1.0

A classic arcade Breakout / Brick Breaker game built with Python and `pygame-ce` as part of my hands-on game development fundamentals series (following Snake and Pong).

## Features
- Locked **60 FPS** game loop using `pygame.time.Clock`
- Smooth continuous paddle movement (**Arrow Keys** or **A / D**)
- Clean `pygame.Rect` collision detection for walls, paddle, and bricks
- **5 × 10** destructible rainbow brick grid
- Score counter, 3 lives, and **Win / Game Over** screens with instant **`R`** restart

## How to Run
1. Install `pygame-ce`:
   ```bash
   python3 -m pip install pygame-ce
   ```
2. Run the game:
   ```bash
   python3 breakout.py
   ```

## Controls
- **Move Paddle:** `Left / Right Arrow` or `A / D`
- **Restart (after Win / Game Over):** `R`

## Planned Upgrades
- Paddle hit-angle control (bouncing at sharper angles near the edges)
- Sound effects and particle bursts on brick break
- Multi-level brick layouts and power-ups
