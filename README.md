# Python 3D FPS Prototype (CS-Style Game Foundation)

This is a foundation for a 3D First-Person Shooter (FPS) game built with Python and the Ursina engine.

Please note that generating a "highly restored CS game" directly through a text prompt is impossible because a game like Counter-Strike relies on thousands of high-quality 3D models, textures, animations, sound effects, complex networking, and a heavy C++ game engine (Source Engine).

However, this Python prototype gives you a fully working 3D engine foundation with:
* First-person movement and looking controls.
* A basic map with a sky and ground.
* Randomly generated crate-like obstacles.
* A gun model attached to the player.
* A hitscan shooting mechanic (raycast) where shooting crates makes them flash red.

## How to run on Windows

### 1. Install Dependencies
You need to install the required Python libraries. Open your command prompt (cmd) or PowerShell and run:
```bash
pip install -r requirements.txt
```
*(This will install the Ursina game engine and PyInstaller).*

### 2. Run the Game
Run the game script directly using Python:
```bash
python main.py
```
* **W, A, S, D**: Move
* **Space**: Jump
* **Mouse**: Look around
* **Left Click**: Shoot
* **Escape**: Quit the game

### 3. Build a Standalone Windows Executable (.exe)
To package this game into a standalone `.exe` file that you can share with your friends (without them needing to install Python), run this command:

```bash
pyinstaller --onefile --noconsole main.py
```

Once the command finishes, your executable will be located in the newly created `dist/` folder as `main.exe`.
