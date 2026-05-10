# Plotly authoring guide

## When this is the right method
Numeric data → chart. See `methods.md` § 1 for the full chart-name table.

## Standard imports & save pattern
```python
import plotly.graph_objects as go
from plotly.subplots import make_subplots

fig = go.Figure()
# ... add traces ...
fig.update_layout(...)

# Defaults: SVG. Other: PNG (scale=2), PDF.
fig.write_image("outputs/<name>.svg")
fig.write_image("outputs/<name>.png", scale=2)
fig.write_image("outputs/<name>.pdf")
```

`kaleido` must be installed alongside `plotly`. SVG is always preferred for embedding.

## Layout polish (use this on every chart)
```python
fig.update_layout(
    title=dict(text="<b>Title</b>", font=dict(size=22), x=0.5, xanchor="center"),
    plot_bgcolor="rgba(250,250,250,0.8)",
    paper_bgcolor="white",
    height=600, width=1100,
    legend=dict(orientation="h", y=-0.12),
    margin=dict(l=60, r=40, t=80, b=60),
)
fig.update_xaxes(showgrid=True, gridcolor="rgba(128,128,128,0.2)")
fig.update_yaxes(showgrid=True, gridcolor="rgba(128,128,128,0.2)")
```

## Trace recipes (one-liners)
| Need | Code |
|---|---|
| Line | `go.Scatter(x=, y=, mode="lines+markers", name=...)` |
| Stacked bar | `go.Bar(...)` × N + `fig.update_layout(barmode="stack")` |
| Histogram | `go.Histogram(x=, nbinsx=30)` |
| Box | `go.Box(y=, name=)` |
| Heatmap | `go.Heatmap(z=, x=, y=, colorscale="Viridis")` |
| Sankey | `go.Sankey(node=dict(label=...), link=dict(source=..., target=..., value=...))` |
| Treemap | `go.Treemap(labels=, parents=, values=)` |
| Sunburst | `go.Sunburst(labels=, parents=, values=)` |
| Radar | `go.Scatterpolar(r=, theta=, fill="toself")` |
| Candlestick | `go.Candlestick(x=, open=, high=, low=, close=)` |
| 3D scatter | `go.Scatter3d(x=, y=, z=, mode="markers")` |
| 3D surface | `go.Surface(z=Z)` |
| Funnel | `go.Funnel(y=, x=)` |
| Parallel coords | `go.Parcoords(dimensions=[dict(label=, values=), ...])` |

## Subplots
```python
fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                    subplot_titles=("<b>Top</b>", "<b>Bottom</b>"),
                    row_heights=[0.65, 0.35], vertical_spacing=0.08)
fig.add_trace(go.Scatter(...), row=1, col=1)
fig.add_trace(go.Bar(...),      row=2, col=1)
```

## Color palettes (accessible)
- Sequential: `Viridis`, `Cividis`, `Plasma`
- Diverging: `RdBu`, `BrBG`
- Categorical: `Plotly`, `D3`, `T10` — or pass custom hex list to `marker.color`.
- Brand-y custom: `["#7c5cff", "#4dd9ff", "#2ee08a", "#ff5a1f", "#ff3d2e"]`

## Japanese fonts
On Linux, install `noto-fonts-cjk` and set:
```python
fig.update_layout(font=dict(family="Noto Sans CJK JP, Noto Sans, sans-serif"))
```
If text comes out as `□` (tofu), fall back to PNG so the rasterized fallback still ships fonts, or switch to a system that has `IPAexGothic`.

## Writing dynamic / animated charts
```python
fig.frames = [go.Frame(data=[go.Scatter(x=..., y=...)], name=str(t)) for t in steps]
fig.update_layout(updatemenus=[dict(type="buttons", buttons=[dict(label="Play", method="animate", args=[None])])])
fig.write_html("anim.html")  # Animation needs HTML — but HTML is excluded in this skill.
```
**For animation, use `references/animation.md` (matplotlib/Manim) — Plotly animation requires HTML.**

## Pitfalls
- `fig.write_image` requires `kaleido`. If missing: `pip install kaleido`.
- For very large datasets, sample before plotting; SVG explodes in size.
- `update_layout(font=dict(size=...))` does NOT cascade into traces' `textfont`; set per-trace if needed.
