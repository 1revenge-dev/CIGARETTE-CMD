#!/usr/bin/env python3
"""Wide pixel-art lighter animation rendered directly in Windows Terminal/CMD."""
from __future__ import annotations
import ctypes
import os
import shutil
import sys
import time
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent
FRAME_DIR = ROOT / "assets" / "frames"
FPS = 18
# Fast, readable timing. The failed strike is a short pause with no particle effect.
BEATS = [
    (0.00, 0.65, 0),   # hands settle into the wide frame
    (0.65, 1.45, 1),   # lighter moves in / lid opens
    (1.45, 1.90, 2),   # first attempt: no ignition
    (1.90, 2.85, 3),   # second attempt: flame appears
    (2.85, 4.10, 4),   # flame meets the cigarette
    (4.10, 7.00, 5),   # ember and smoke
]
DURATION = 7.0
TRANSITION = 0.16


def enable_ansi() -> None:
    if os.name == "nt":
        try:
            kernel = ctypes.windll.kernel32
            handle = kernel.GetStdHandle(-11)
            mode = ctypes.c_uint()
            if kernel.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel.SetConsoleMode(handle, mode.value | 0x0004 | 0x0008)
        except Exception:
            pass


def terminal_size() -> tuple[int, int]:
    size = shutil.get_terminal_size((120, 42))
    return max(80, min(size.columns, 180)), max(30, min(size.lines, 70))


def load_frames() -> list[Image.Image]:
    result = []
    for i in range(6):
        path = FRAME_DIR / f"frame_{i:02d}.png"
        if not path.is_file():
            raise FileNotFoundError(f"Missing artwork: {path}")
        with Image.open(path) as im:
            result.append(im.convert("RGB").copy())
    return result


def pose_at(t: float) -> Image.Image:
    for i, (start, end, pose) in enumerate(BEATS):
        if start <= t < end:
            next_pose = BEATS[i + 1][2] if i + 1 < len(BEATS) else pose
            blend_start = max(start, end - TRANSITION)
            alpha = max(0.0, min(1.0, (t - blend_start) / TRANSITION)) if next_pose != pose else 0.0
            return Image.blend(FRAMES[pose], FRAMES[next_pose], alpha) if alpha else FRAMES[pose]
    return FRAMES[-1]


def render_halfblocks(img: Image.Image, cols: int, rows: int) -> str:
    # Two vertical pixels per terminal cell; no title, labels, counters or overlays.
    pixel_h = max(2, (rows - 1) * 2)
    img = img.resize((cols, pixel_h), Image.Resampling.NEAREST)
    px = img.load()
    lines = []
    for y in range(0, pixel_h - 1, 2):
        parts = []
        for x in range(cols):
            tr, tg, tb = px[x, y]
            br, bg, bb = px[x, y + 1]
            parts.append(f"\x1b[38;2;{tr};{tg};{tb}m\x1b[48;2;{br};{bg};{bb}m▀")
        lines.append("".join(parts) + "\x1b[0m")
    return "\x1b[H" + "\n".join(lines)


def main() -> int:
    global FRAMES
    enable_ansi()
    try:
        FRAMES = load_frames()
    except (OSError, ValueError) as exc:
        print(f"Artwork error: {exc}")
        return 1
    cols, rows = terminal_size()
    sys.stdout.write("\x1b[2J\x1b[?25l")
    sys.stdout.flush()
    start = time.perf_counter()
    frame_no = 0
    try:
        while True:
            now = time.perf_counter()
            t = (now - start) % DURATION
            cols, rows = terminal_size()
            frame = pose_at(t)
            sys.stdout.write(render_halfblocks(frame, cols, rows))
            sys.stdout.flush()
            frame_no += 1
            delay = start + frame_no / FPS - time.perf_counter()
            if delay > 0:
                time.sleep(delay)
    except KeyboardInterrupt:
        pass
    finally:
        sys.stdout.write("\x1b[0m\x1b[?25h\x1b[2J\x1b[H")
        sys.stdout.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
