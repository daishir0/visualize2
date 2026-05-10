# svg-precision authoring guide

## When to use
- Icons, badges, simple logos
- Pixel-precise technical block diagrams
- Spec-driven (input JSON, output SVG) where reproducibility matters

## Workflow
1. Build a **spec.json** (scene graph)
2. Write the **SVG** by hand from the spec
3. (Optional) Validate: ensure no NaN, no missing viewBox, all `id`s referenced exist
4. (Optional) Convert to PNG/PDF with `scripts/svg_to_pdf.py`

## Spec.json shape
```json
{
  "canvas": {
    "viewBox": "0 0 480 320",
    "width": 480, "height": 320,
    "background": "#ffffff"
  },
  "defs": [
    { "id": "arrowhead", "type": "marker", "viewBox": "0 0 10 10",
      "refX": 8, "refY": 5, "markerWidth": 6, "markerHeight": 6,
      "orient": "auto-start-reverse",
      "children": [{ "type": "path", "d": "M0 0 L10 5 L0 10 z", "fill": "#0a0a0a" }] }
  ],
  "scene": [
    { "type": "group", "transform": "translate(24,24)",
      "children": [
        { "type": "rect", "x": 0,  "y": 80, "width": 96, "height": 56, "rx": 8, "fill": "#0a0a0a" },
        { "type": "text", "x": 48, "y": 112, "text": "Source", "fill": "#ffffff",
          "fontSize": 14, "textAnchor": "middle" }
      ]
    }
  ]
}
```

## Hard rules
- **viewBox is mandatory** — without it, scaling is broken.
- **All coords on a 4px grid** (every x, y, width, height divisible by 4). Hairlines look good, things align.
- **No drop shadows.** Use 1px hairline borders for separation.
- **Round to 3-4 decimal places** — never write `123.456789`.
- **Reusable items go in `<defs>`** (markers, gradients, clipPaths) — reference by `url(#id)`.
- Prefer absolute coordinates; use `transform="translate(...)"` only on whole groups.

## SVG skeleton (handle-authored)
```svg
<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 320" width="480" height="320">
  <defs>
    <marker id="arrowhead" viewBox="0 0 10 10" refX="8" refY="5"
            markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M0 0 L10 5 L0 10 z" fill="#0a0a0a"/>
    </marker>
  </defs>
  <rect width="480" height="320" fill="#ffffff"/>
  <g transform="translate(24,24)">
    <!-- scene contents -->
  </g>
</svg>
```

## Color systems
- **High-contrast monochrome**: `#0a0a0a`, `#6b6b6b`, `#cccccc`, `#fafafa`
- **One accent**: e.g., `#ff5a1f` (atomic tangerine) or `#7c5cff` (electric purple)
- **Avoid bright reds + greens together** for color-blind safety.

## Convert to PNG/PDF
```bash
run_python ~/.claude/skills/visualize2/scripts/svg_to_pdf.py outputs/icon.svg outputs/icon.pdf
run_python ~/.claude/skills/visualize2/scripts/svg_to_pdf.py outputs/icon.svg outputs/icon.png --scale 2
```

## When NOT to use
- Anything data-driven → Plotly
- Architecture diagrams → D2 / PlantUML
- Animation → matplotlib

## Pitfalls
- Forgetting viewBox makes the SVG behave differently in browsers vs. Inkscape vs. cairosvg.
- Using `<style>` with class selectors fails in some viewers; prefer inline attributes.
- Web fonts won't be embedded — use system font stacks like `system-ui, sans-serif`.
