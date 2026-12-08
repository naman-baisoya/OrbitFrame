# OrbitFrame — Procedural Documentary Animation Starter

OrbitFrame is a small, open-source Python starter project for creating educational documentary visuals with code.

The first example creates a short, stylized animation explaining how the solar wind interacts with Earth's magnetic field. It renders individual frames with Pillow and combines them into an MP4 with FFmpeg.

## What it does

- Generates a 1280×720 animation at 24 frames per second.
- Draws the Sun, Earth, a simplified magnetic field, and moving solar-wind particles.
- Uses deterministic particle paths so renders are repeatable.
- Separates rendering logic from the example scene.
- Provides a starting point for adding new scenes, visual elements, and transitions.

This is an initial starter project, not a finished documentary-production platform. Contributions, testing, documentation improvements, and new scenes are welcome.

## Requirements

- Python 3.10+
- Pillow
- FFmpeg installed and available on your PATH

Install Python dependencies:

```bash
python -m pip install -r requirements.txt
```

Check FFmpeg:

```bash
ffmpeg -version
```

## Render the example

From the project root:

```bash
python -m orbitframe.render --output output/solar_wind.mp4
```

Optional settings:

```bash
python -m orbitframe.render --output output/test.mp4 --seconds 8 --fps 24 --width 1280 --height 720
```

The script creates the output directory if needed. It writes temporary PNG frames to a temporary folder and removes them after FFmpeg finishes successfully.

## Project structure

```text
orbitframe-starter/
├── orbitframe/
│   ├── __init__.py
│   ├── drawing.py
│   └── render.py
├── examples/
│   └── scene_notes.md
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── requirements.txt
└── .gitignore
```

## Roadmap

- [ ] Add reusable scene transitions.
- [ ] Add a timeline and keyframe system.
- [ ] Add layered parallax backgrounds.
- [ ] Add captions and subtitle export.
- [ ] Add unit tests for drawing and timing utilities.
- [ ] Add more science-documentary example scenes.

## Accuracy note

The magnetic field and particle paths in this example are illustrative, not a scientific simulation. Use verified scientific sources and clearly label simplified visualizations in educational work.

## License

MIT. See [LICENSE](LICENSE).
