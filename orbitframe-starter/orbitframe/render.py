"""Render the sample OrbitFrame scene to MP4 using FFmpeg."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import tempfile
from pathlib import Path

from .drawing import draw_scene


def render(output: Path, seconds: float, fps: int, width: int, height: int) -> None:
    if shutil.which("ffmpeg") is None:
        raise RuntimeError("FFmpeg was not found. Install FFmpeg and ensure it is on your PATH.")
    if seconds <= 0 or fps <= 0 or width < 320 or height < 180:
        raise ValueError("Use positive seconds/FPS and a frame size of at least 320x180.")

    total_frames = round(seconds * fps)
    output.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="orbitframe_") as temp_dir:
        frame_dir = Path(temp_dir)
        for frame_number in range(total_frames):
            image = draw_scene(frame_number, width, height, total_frames)
            image.save(frame_dir / f"frame_{frame_number:06d}.png")

        command = [
            "ffmpeg", "-y", "-framerate", str(fps),
            "-i", str(frame_dir / "frame_%06d.png"),
            "-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-crf", "18", "-movflags", "+faststart",
            str(output),
        ]
        subprocess.run(command, check=True)


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the OrbitFrame solar-wind example.")
    parser.add_argument("--output", type=Path, default=Path("output/solar_wind.mp4"))
    parser.add_argument("--seconds", type=float, default=12.0)
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--width", type=int, default=1280)
    parser.add_argument("--height", type=int, default=720)
    args = parser.parse_args()

    try:
        render(args.output, args.seconds, args.fps, args.width, args.height)
    except (RuntimeError, ValueError, subprocess.CalledProcessError) as exc:
        raise SystemExit(f"Render failed: {exc}") from exc
    print(f"Rendered video: {args.output.resolve()}")


if __name__ == "__main__":
    main()
