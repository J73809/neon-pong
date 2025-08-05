# Neon Pong

A classic Pong remake built with **Pygame**, featuring glowing neon effects, dynamic difficulty, and responsive paddle control.

---

## Features

- **Neon visual effects** with glowing text and sprites
- Two-player paddle control (W/S and UP/DOWN)
- Dynamic difficulty:
  - Ball speed increases every bounce
  - Paddle speed increases every 2 bounces
- Sound effects on bounce and score
- Auto-reset ball after scoring
- Edge collision and paddle collision detection

---

## Controls

| Player        | Controls    |
|---------------|-------------|
| Left Paddle   | `W` / `S`   |
| Right Paddle  | `UP` / `DOWN` |

---

## Requirements

- Python 3.7+
- Pygame (`pip3 install pygame`)

---

## How It Works

- The ball starts in the center and moves in a random direction.
- On paddle collision:
  - Ball reverses X direction
  - Ball speed increases
  - Every 2 bounces, paddle speed increases
- On top/bottom wall collision:
  - Ball reverses Y direction
- On score:
  - Ball resets
  - Speed resets
  - Score is incremented

---

## Setup

```bash
git clone https://github.com/your-username/neon-pong.git
cd neon-pong
python main.py
```
