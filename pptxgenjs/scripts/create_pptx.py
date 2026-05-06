#!/usr/bin/env python3
"""Create a PowerPoint presentation using PptxGenJS via Node.js.

Usage:
    python create_pptx.py [output_path]

This script generates a sample presentation. Modify the NODE_SCRIPT
variable or use it as a template for custom presentations.
"""
import subprocess
import sys
import os
import shutil

def check_node():
    if not shutil.which("node"):
        print("Error: Node.js is not installed or not in PATH.")
        sys.exit(1)

def check_pptxgenjs():
    result = subprocess.run(["node", "-e", "require('pptxgenjs')"],
                            capture_output=True, text=True)
    if result.returncode != 0:
        print("PptxGenJS not found. Installing...")
        subprocess.run(["npm", "install", "pptxgenjs"], check=True)

def create_presentation(output_path="output.pptx"):
    node_script = f"""
const PptxGenJS = require("pptxgenjs");

const pptx = new PptxGenJS();
pptx.layout = "LAYOUT_WIDE";

// Slide 1 - Title
const slide1 = pptx.addSlide();
slide1.background = {{ fill: "003366" }};
slide1.addText("Presentation Title", {{
    x: 0.5, y: 1.5, w: "90%", h: 1.5,
    fontSize: 44, color: "FFFFFF", bold: true,
    align: "center"
}});
slide1.addText("Subtitle goes here", {{
    x: 0.5, y: 3.0, w: "90%", h: 0.8,
    fontSize: 24, color: "CCCCCC",
    align: "center"
}});

// Slide 2 - Content
const slide2 = pptx.addSlide();
slide2.addText("Key Points", {{
    x: 0.5, y: 0.3, w: "90%", h: 0.8,
    fontSize: 32, bold: true, color: "003366"
}});
slide2.addText([
    {{ text: "Point 1: Overview", options: {{ bullet: true, fontSize: 20 }} }},
    {{ text: "Point 2: Details", options: {{ bullet: true, fontSize: 20 }} }},
    {{ text: "Point 3: Summary", options: {{ bullet: true, fontSize: 20 }} }}
], {{ x: 0.8, y: 1.5, w: "85%", h: 3 }});

// Slide 3 - Table
const slide3 = pptx.addSlide();
slide3.addText("Data Table", {{
    x: 0.5, y: 0.3, w: "90%", h: 0.8,
    fontSize: 32, bold: true, color: "003366"
}});
const tableRows = [
    [
        {{ text: "Item", options: {{ bold: true, fill: {{ color: "003366" }}, color: "FFFFFF" }} }},
        {{ text: "Value", options: {{ bold: true, fill: {{ color: "003366" }}, color: "FFFFFF" }} }},
        {{ text: "Status", options: {{ bold: true, fill: {{ color: "003366" }}, color: "FFFFFF" }} }}
    ],
    [{{ text: "Alpha" }}, {{ text: "100" }}, {{ text: "Done" }}],
    [{{ text: "Beta" }}, {{ text: "200" }}, {{ text: "Pending" }}],
    [{{ text: "Gamma" }}, {{ text: "300" }}, {{ text: "In Progress" }}]
];
slide3.addTable(tableRows, {{
    x: 0.5, y: 1.5, w: 9.0,
    border: {{ type: "solid", pt: 1, color: "999999" }},
    colW: [3, 3, 3]
}});

pptx.writeFile({{ fileName: "{output_path}" }})
    .then(() => console.log("Created: {output_path}"))
    .catch(err => {{ console.error(err); process.exit(1); }});
"""
    result = subprocess.run(["node", "-e", node_script],
                            capture_output=True, text=True)
    if result.returncode != 0:
        print(f"Error: {{result.stderr}}")
        sys.exit(1)
    print(result.stdout.strip())

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "output.pptx"
    out = os.path.abspath(out)
    check_node()
    check_pptxgenjs()
    create_presentation(out)
