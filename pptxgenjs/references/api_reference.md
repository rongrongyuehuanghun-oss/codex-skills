# PptxGenJS API Reference

Core concepts and common API calls for building PowerPoint files.

## Installation

```bash
npm install pptxgenjs
```

## Basic Usage

```js
const PptxGenJS = require("pptxgenjs");
const pptx = new PptxGenJS();

const slide = pptx.addSlide();
slide.addText("Hello World", { x: 1, y: 1, fontSize: 24 });

await pptx.writeFile({ fileName: "output.pptx" });
```

## Presentation Options

| Property | Example | Description |
|----------|---------|-------------|
| `layout` | `pptx.layout = "LAYOUT_WIDE"` | `LAYOUT_16x9`, `LAYOUT_4x3`, or custom via `defineLayout()` |
| `author` | `pptx.author = "Team"` | Sets document author metadata |
| `title` | `pptx.title = "Report"` | Sets document title |
| `subject` | `pptx.subject = "Q1"` | Sets document subject |

## Slide Methods

| Method | Description |
|--------|-------------|
| `addSlide()` | Add a new blank slide |
| `slide.background = { fill: "HEX" }` | Set slide background color |
| `slide.addText(text, opts)` | Add text box |
| `slide.addShape(shape, opts)` | Add a shape |
| `slide.addImage(opts)` | Add an image |
| `slide.addTable(rows, opts)` | Add a table |
| `slide.addChart(type, data, opts)` | Add a chart |
| `slide.addNotes(text)` | Add speaker notes |

## Text Options

```js
slide.addText("Title", {
  x: 0.5, y: 0.5, w: 9, h: 1,
  fontSize: 36, bold: true, color: "003366",
  fontFace: "Microsoft YaHei",
  align: "center", valign: "middle"
});
```

Supports arrays for bullet lists:

```js
slide.addText([
  { text: "Item A", options: { bullet: true, fontSize: 18 } },
  { text: "Item B", options: { bullet: true, fontSize: 18 } }
], { x: 0.5, y: 1.5, w: 8, h: 3 });
```

## Shapes

Common shapes:

- `pptx.shapes.RECTANGLE`
- `pptx.shapes.ROUNDED_RECTANGLE`
- `pptx.shapes.OVAL`
- `pptx.shapes.LINE`
- `pptx.shapes.RIGHT_TRIANGLE`

```js
slide.addShape(pptx.shapes.RECTANGLE, {
  x: 0, y: 0, w: "100%", h: 0.5,
  fill: { color: "003366" }
});
```

## Images

```js
slide.addImage({
  path: "./logo.png",
  x: 8, y: 0.2, w: 1.5, h: 1.5
});
```

Supports `data` (base64) instead of `path` for inline images.

## Tables

```js
const rows = [
  [
    { text: "Header", options: { bold: true, fill: { color: "003366" }, color: "FFFFFF" } },
    { text: "Value", options: { bold: true, fill: { color: "003366" }, color: "FFFFFF" } }
  ],
  [{ text: "Row 1" }, { text: "100" }],
  [{ text: "Row 2" }, { text: "200" }]
];

slide.addTable(rows, {
  x: 0.5, y: 1.5, w: 9,
  colW: [3, 6],
  border: { type: "solid", pt: 1, color: "CCCCCC" }
});
```

## Charts

Supported chart types:

- `pptx.charts.BAR`
- `pptx.charts.LINE`
- `pptx.charts.PIE`
- `pptx.charts.DOUGHNUT`
- `pptx.charts.AREA`
- `pptx.charts.SCATTER`

```js
const chartData = [
  { name: "Series 1", labels: ["Q1","Q2","Q3","Q4"], values: [10, 20, 30, 40] }
];

slide.addChart(pptx.charts.BAR, chartData, {
  x: 0.5, y: 1.5, w: 9, h: 4,
  showValue: true,
  catAxisOrientation: "minMax",
  valAxisOrientation: "minMax"
});
```

## Output

```js
// Write to file (Node.js)
await pptx.writeFile({ fileName: "presentation.pptx" });

// Write to buffer (browser / streams)
const buffer = await pptx.writeBuffer();
```

## Links & Resources

- GitHub: https://github.com/gitbrent/PptxGenJS
- Docs: https://gitbrent.github.io/PptxGenJS/
