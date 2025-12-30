# Malenia 2D Boss Fight Prototype

A standalone 2D Boss Fight implemented in Python using `pygame`, inspired by the Malenia encounter from Elden Ring. This project focuses on Boss AI State Machines, animation handling, and game mechanics.

## 🎮 Features
- **Boss AI State Machine**:
    - **Phases**: Currently Phase 1 (Aggressive Melee).
    - **Behavior**: Uses distance-based logic to switch between Chasing, Walking, and Attacking.
    - **Attacks**:
        - **Slash Combo**: 2 or 3 hit sword combos.
        - **Vertical Slash**: Overhead heavy attack.
        - **Uppercut**: Low-to-high jumping attack.
        - **Kick**: Fast close-range disruptor.
        - **Grab**: High-damage punishment for getting too close.
        - **Thrust**: High-speed gap closer that crosses the screen.
- **Player Mechanics**:
    - **Movement**: Jump (Space/Up), Dash (Shift), Left/Right.
    - **Combat**: I-frames (invulnerability) on hit with visual feedback.
    - **Physics**: Gravity and Ground collision system.
- **Tools**:
    - `animation_viewer.py`: A utility script to inspect sprite sheet rows and frames.

## 🚀 How to Run
1. Install Pygame:
   ```bash
   pip install pygame
   ```
2. Run the Game:
   ```bash
   python main.py
   ```
3. Run the Animation Viewer:
   ```bash
   python animation_viewer.py
   ```

## 🛠 Project Structure
- `main.py`: Entry point and Game Loop.
- `boss.py`: Boss class containing the State Machine and Attack Logic.
- `player.py`: Player movement and stats.
- `entity.py`: Base class handling Gravity and Collision.
- `support.py`: Sprite loading utilities.
- `tile.py`: Ground texture generation.
- `settings.py`: Global constants.

## 📅 Roadmap & To-Do
- [x] Basic Movement & Physics
- [x] Boss Phase 1 Attacks (Slash, Kick, Grab, thrust)
- [x] Boss AI (Chasing & Distance Management)
- [ ] **Phase 2 Implementation**:
    - Scarlet Rot mechanics (Area of Effect damage).
    - "Waterfowl Dance" (Special ultimate attack).
    - Transformation visuals.
- [ ] **Combat Polish**:
    - Hitboxes vs Hurtboxes (Precision tuning).
    - Attack Parrying / Guarding for Player.
    - Sound Effects & Music.
- [ ] **Visuals**:
    - Background Art.
    - Particle Effects (Dust on jump, blood/sparks on hit).
