
# 🚬 CIGARETTE CMD CINEMA

**A cinematic pixel-art animation running directly inside the Windows terminal.**

CIGARETTE CMD CINEMA is a Python-based terminal animation project that recreates a cinematic cigarette-lighting scene using detailed pixel-art illustrations, animated frames, and ANSI true-color rendering.

No separate graphics window. No game engine. Just pixel art rendered directly inside your terminal.

## 🎬 Features

- Detailed pixel-art human hands.
- Pixel-art cigarette and metallic flip-top lighter.
- Cinematic left-to-right hand movement.
- Animated lighter opening sequence.
- First ignition attempt fails.
- Second ignition attempt produces a flame.
- Animated flame and glowing cigarette ember.
- Animated smoke effects.
- Wide cinematic composition.
- ANSI true-color terminal rendering.
- Frame-based animation.
- Runs directly inside Windows Terminal or compatible terminals.

## 🛠️ How It Was Made

The project combines several techniques:

**1. Artwork**

The visual assets are created as pixel-art illustrations and organized into animation frames.

**2. Python Animation Engine**

Python controls the animation sequence, frame timing, positioning, and transitions between scenes.

**3. Terminal Rendering**

Pillow processes the raster artwork. The renderer converts image pixels into ANSI true-color output using Unicode half-block characters.

**4. Animation**

Individual frames are displayed in sequence to simulate movement, ignition, fire, glowing embers, and smoke.

## 💻 Technologies

- Python
- Pillow (PIL)
- ANSI escape sequences
- Unicode half-block rendering
- PNG artwork assets

## 🚀 Installation

### Requirements

- Windows 10 or Windows 11
- Python 3
- Windows Terminal recommended
- ANSI true-color support

### Run

1. Download or clone this repository.
2. Extract the project.
3. Open the project directory.
4. Install dependencies:

```bash
py -m pip install -r requirements.txt
```

5. Start the animation:

```bash
py main.py
```

Alternatively, run `run.bat` if included.

## 📁 Project Structure

```text
CIGARETTE-CMD-CINEMA/
│
├── main.py
├── run.bat
├── requirements.txt
├── README.md
│
└── assets/
    └── frames/
        ├── frame_00.png
        ├── frame_01.png
        ├── frame_02.png
        └── ...
```

## ⚙️ Technical Notes

- Designed for terminal-based playback.
- Uses raster artwork instead of manually constructed ASCII characters.
- Terminal dimensions affect the rendered image quality.
- Windows Terminal is recommended for the best visual experience.
- No administrator privileges should be required.

## 🎨 Artwork & Credits

The project uses AI-assisted pixel-art image generation and Python-based image processing and animation.

The animation engine, terminal rendering implementation, and project integration are separate from the artwork generation process.

## 📜 License

Choose a license before publishing this repository. Make sure the artwork and generated assets are compatible with the rights you have to distribute them.

---

**Built with Python. Rendered in the terminal. Inspired by cinematic pixel art.**

Completely made by AI i don't claim i made this myself

