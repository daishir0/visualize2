# Animation authoring guide (matplotlib / Manim)

## Default: matplotlib.animation
- Lightweight (no LaTeX, no Cairo)
- Output: MP4 (FFMpegWriter) and/or GIF (PillowWriter)
- Render: `pip install matplotlib` and ensure `ffmpeg` is on PATH for MP4

## When to upgrade to Manim
Pick Manim **only** if:
- The user explicitly asks for "Manim" or "3Blue1Brown style"
- The animation needs LaTeX-quality math (multi-line equations, proofs)
- The viewer expects a polished, slow, narrative pacing

Manim cost: heavy install (LaTeX, Cairo, ffmpeg), longer render times. Default to matplotlib.

## matplotlib animation skeleton
```python
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter, FFMpegWriter
import numpy as np

fig, ax = plt.subplots(figsize=(10, 4), dpi=120)
ax.set_xlim(0, 10); ax.set_ylim(0, 4)
ax.set_aspect("equal"); ax.axis("off")
fig.patch.set_facecolor("#fafafa")

# ... build static scene (boxes, labels, axes) ...

# An "animatable" object
packet, = ax.plot([0], [0], marker="o", markersize=12, color="#ff5a1f")

def update(frame):
    # Compute positions for this frame
    # ease-in-out helper:
    # t_e = 3*t**2 - 2*t**3
    packet.set_data([x_at(frame)], [y_at(frame)])
    return packet,

anim = FuncAnimation(fig, update, frames=120, interval=33, blit=True)
```

## Saving — write BOTH MP4 and GIF
```python
# MP4 — codec fallback for systems without libx264
anim.save("outputs/data_flow.mp4",
          writer=FFMpegWriter(fps=30, bitrate=2400, codec="mpeg4"),
          dpi=120)
# GIF — no ffmpeg needed
anim.save("outputs/data_flow.gif",
          writer=PillowWriter(fps=30), dpi=90)
plt.close(fig)
```

If `libx264` is not installed in the system's ffmpeg, codec must be `mpeg4` (still widely playable). Detect by:
```bash
ffmpeg -codecs 2>/dev/null | grep -E "h264|libx264"
```

## Easing
For natural-feeling motion, never linear. Use:
```python
def ease_in_out(t):  # cubic
    return 3*t**2 - 2*t**3
```

## Frames-per-stage pattern (multi-step sequences)
```python
n_stages = len(stages)
frames_per_stage = 30
total = (n_stages - 1) * frames_per_stage + 20  # +pause

def update(frame):
    if frame < (n_stages - 1) * frames_per_stage:
        seg = frame // frames_per_stage
        t = (frame % frames_per_stage) / frames_per_stage
        t_e = 3*t**2 - 2*t**3
        # interpolate from stage[seg] to stage[seg+1]
    else:
        # held final state
```

## Phased reveal pattern (for explainers)
Reveal elements at specific frame ranges:
```python
def update(frame):
    if frame < 30:
        labels.set_alpha(frame / 30)
    elif 30 <= frame < 60:
        sq_a.set_alpha((frame - 30) / 30 * 0.6)
    # ... and so on
```

## Quality bar for video
- Keep duration ≤ 10s for casual use; 30s+ only when narrative requires it
- 30 fps for smoothness; 24 fps acceptable
- 1080p (≈1920×1080) is plenty; oversize burns bandwidth
- Add 1–2s "held final frame" so the last state is readable

## Manim quick reference (only when explicitly requested)
```python
from manim import Scene, Square, Polygon, MathTex, FadeIn, FadeOut, Write, Create

class Demo(Scene):
    def construct(self):
        eq = MathTex("a^2", "+", "b^2", "=", "c^2")
        self.play(Write(eq))
        self.wait(2)
```
Render: `manim -pqh demo.py Demo` (1080p) / `-pql` (preview).

## File-size watch
GIFs of 1200×480 at 30 fps run ~250–500 KB for a few seconds; if your GIF balloons past a few MB, reduce dimensions or frame rate.
