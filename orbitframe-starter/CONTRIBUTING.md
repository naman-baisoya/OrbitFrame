# Contributing

Thanks for your interest in OrbitFrame!

## Good first contributions

- Improve the README with tested setup instructions.
- Add a new educational scene.
- Improve the visual design while keeping the animation deterministic.
- Add tests for frame timing or drawing helpers.
- Improve error messages when Pillow or FFmpeg is unavailable.

## Contribution guidelines

1. Open an issue describing the change before large modifications.
2. Keep each pull request focused.
3. Explain how you tested your change.
4. Do not claim scientific accuracy for illustrative visuals.
5. Include attribution and licensing details for any external assets.

## Local checks

```bash
python -m compileall orbitframe
python -m orbitframe.render --output output/check.mp4 --seconds 3
```
