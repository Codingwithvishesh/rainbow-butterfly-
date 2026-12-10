# Rainbow Butterfly Curve

A rainbow butterfly drawn from one math formula in pure Python. 1,400 points, glowing dots and spokes.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys + math

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_butterfly_curve.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_butterfly_curve", every=1)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
The butterfly curve formula (exp, sin and cos) gives every point of the wings. The turtle joins 1,400 points, adds a dot and a spoke to the center on every 7th point, and a moving color wheel paints the wings.

## Follow
Instagram: @codingwithvishesh
