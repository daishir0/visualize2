# Excalidraw authoring guide

## When to use
Whiteboard-style sketches that *invite editing*. Pick this when the artifact is a discussion starter, not a finished asset.

## Output
Write `.excalidraw` JSON (format v2). Tell the user to open it at https://excalidraw.com via **File → Open**. From there, PNG/SVG export is one click.

## Format skeleton
```json
{
  "type": "excalidraw",
  "version": 2,
  "source": "https://excalidraw.com",
  "elements": [ /* array of elements */ ],
  "appState": { "gridSize": 20, "viewBackgroundColor": "#ffffff" },
  "files": {}
}
```

## Element types & required keys

### rectangle / ellipse / diamond
```json
{
  "id": "box1", "type": "rectangle",
  "x": 60, "y": 120, "width": 160, "height": 80, "angle": 0,
  "strokeColor": "#1e1e1e", "backgroundColor": "#a5d8ff",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 1, "opacity": 100,
  "groupIds": [], "frameId": null,
  "roundness": {"type": 3},
  "seed": 1, "version": 1, "versionNonce": 1, "isDeleted": false,
  "boundElements": [], "updated": 1, "link": null, "locked": false
}
```

### text
```json
{
  "id": "lbl1", "type": "text",
  "x": 90, "y": 150, "width": 100, "height": 25, "angle": 0,
  "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 1, "strokeStyle": "solid",
  "roughness": 1, "opacity": 100,
  "groupIds": [], "frameId": null, "roundness": null,
  "seed": 2, "version": 1, "versionNonce": 2, "isDeleted": false,
  "boundElements": null, "updated": 1, "link": null, "locked": false,
  "fontSize": 20, "fontFamily": 1, "text": "Web Client",
  "textAlign": "center", "verticalAlign": "middle",
  "containerId": null, "originalText": "Web Client",
  "lineHeight": 1.25, "baseline": 18
}
```

### arrow (with binding)
```json
{
  "id": "a1", "type": "arrow",
  "x": 220, "y": 160, "width": 140, "height": 0, "angle": 0,
  "strokeColor": "#1e1e1e", "backgroundColor": "transparent",
  "fillStyle": "solid", "strokeWidth": 2, "strokeStyle": "solid",
  "roughness": 1, "opacity": 100,
  "groupIds": [], "frameId": null, "roundness": {"type": 2},
  "seed": 9, "version": 1, "versionNonce": 9, "isDeleted": false,
  "boundElements": null, "updated": 1, "link": null, "locked": false,
  "startBinding": {"elementId": "box1", "focus": 0, "gap": 0},
  "endBinding":   {"elementId": "box2", "focus": 0, "gap": 0},
  "lastCommittedPoint": null,
  "startArrowhead": null, "endArrowhead": "arrow",
  "points": [[0, 0], [140, 0]],
  "elbowed": false
}
```

## Required-key checklist (Excalidraw will silently drop bad elements)
Every element needs: `id`, `type`, `x`, `y`, `width`, `height`, `angle`, `strokeColor`, `backgroundColor`, `fillStyle`, `strokeWidth`, `strokeStyle`, `roughness`, `opacity`, `groupIds`, `frameId`, `roundness`, `seed`, `version`, `versionNonce`, `isDeleted`, `boundElements`, `updated`, `link`, `locked`.

For arrows: `startBinding`, `endBinding`, `points`, `startArrowhead`, `endArrowhead`, `lastCommittedPoint`, `elbowed`.
For text: `fontSize`, `fontFamily`, `text`, `textAlign`, `verticalAlign`, `containerId`, `originalText`, `lineHeight`, `baseline`.

## Style palette (default Excalidraw colors)
Background fills: `#a5d8ff` blue · `#ffec99` yellow · `#b2f2bb` green · `#ffc9c9` red · `#d0bfff` purple · `#ffd8a8` orange · `transparent`.
Stroke: `#1e1e1e` (default) · `#e03131`, `#2f9e44`, `#1971c2`, `#f08c00`, `#9c36b5` for accents.
`fontFamily`: `1` = Virgil (handwriting, default), `2` = Helvetica, `3` = Cascadia.

## Fontfamily codes
- `1` — Virgil (hand-drawn feel, recommended for the *sketch* aesthetic)
- `2` — Helvetica (sans, when readability matters)
- `3` — Cascadia (mono, for code labels)

## Pitfalls
- All numeric coords must be integers (no NaN/inf).
- Arrows must reference existing element IDs in `startBinding.elementId` / `endBinding.elementId`.
- The `boundElements` array on rect/ellipse must list arrows that point to/from it for proper rebinding when moved.
