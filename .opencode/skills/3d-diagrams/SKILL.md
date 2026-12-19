---
name: 3D Diagrams
description: Create 3D diagrams (Three.js, Plotly, Blender/GLTF) and publish them to GitHub / GitHub Pages
---

# 3D Diagrams — AI Agent Skill

A portable playbook any AI agent can follow to create a 3D diagram and publish it on GitHub.

No platform-specific tools are required. The agent reads these instructions, writes/copies the diagram files, runs a publish script, and shares the public URL.

---

## When to use this skill

Use it when you need to create and share a 3D diagram, such as:

- An interactive 3D scene on the web (best for sharing — anyone with the link can open it)
- A 3D data visualization (scatter, surface, mesh)
- A 3D model file that GitHub can preview inline (GLTF/GLB)
- A static 3D chart image for a README or doc

## Recommended tool by goal

| Goal | Technology | Output | Best for |
|------|-----------|--------|----------|
| Interactive 3D scene on the web | Three.js (HTML + JS) | `.html` | Sharing via GitHub Pages |
| 3D data visualization | Plotly (Python or JS) | `.html` / `.png` | Scientific / data 3D plots |
| 3D model GitHub can preview | Blender → glTF/GLB | `.glb` / `.gltf` | GitHub's built-in 3D model viewer |
| Static 3D chart image | Matplotlib / Plotly static | `.png` / `.svg` | READMEs and documentation |

## Standard workflow (agent follows these steps)

1. **Pick the tool and format** from the table above.
2. **Write the diagram code.** Copy a starter from `templates/` and edit the marked sections (`// EDIT HERE` / `# EDIT HERE`).
3. **Render locally and verify.** Open `.html` in a browser, or run the Python script and check the output image/HTML.
4. **Publish to GitHub.** Run one of the scripts in `scripts/` (bash, PowerShell, or Python — pick the one for your OS).
5. **Share the URL.** HTML → GitHub Pages URL. Models/images → raw file URL.

## Prerequisites

- **Git** installed
- A **GitHub account**
- **GitHub CLI (`gh`)** installed and authenticated (`gh auth login`) — *used by the publish scripts*
  - If you cannot use `gh`, see the manual fallback below.

## Publishing to GitHub (choose one script)

All scripts do the same thing: create a repo, push the diagram file(s), enable GitHub Pages, and print the public URL.

| OS / shell | Script |
|------------|--------|
| Linux / macOS / Git Bash | `scripts/publish-to-github.sh` |
| Windows (PowerShell) | `scripts/publish-to-github.ps1` |
| Any OS with Python | `scripts/publish-to-github.py` |

### Example (bash)

```bash
bash scripts/publish-to-github.sh my-3d-diagram templates/threejs-scene.html
```

### Example (PowerShell)

```powershell
.\scripts\publish-to-github.ps1 my-3d-diagram templates/threejs-scene.html
```

### Example (Python)

```bash
python scripts/publish-to-github.py my-3d-diagram templates/threejs-scene.html
```

### Manual fallback (no `gh`)

1. Create a new public repository on GitHub.com.
2. Upload the diagram file(s).
3. Go to **Settings → Pages → Branch: main → Save**.
4. The Pages URL appears under the "GitHub Pages" section.

## Editing the templates

Each template has clearly marked editable sections:

- `templates/threejs-scene.html` — look for `// EDIT HERE` in the `CONFIG` block (colors, size, rotation).
- `templates/plotly-3d-scatter.py` — look for `# EDIT HERE` (point count, title, data).
- `templates/blender-glb.py` — look for `# EDIT HERE` (object type, size, export path).

Treat templates as starting points. Change geometry, colors, data, and labels to match the user's request.

## Notes for agents

- Prefer **Three.js HTML** for interactive, shareable diagrams.
- Prefer **Plotly HTML/PNG** for data-driven 3D plots.
- Prefer **GLB** when the user wants a downloadable 3D model GitHub can preview inline.
- Always render and verify locally before publishing.
- Never commit secrets or API keys alongside a diagram.

## Directory layout

```
3d-diagrams/
├── SKILL.md              # this file
├── README.md             # quick start
├── scripts/
│   ├── publish-to-github.sh   # bash
│   ├── publish-to-github.ps1  # PowerShell
│   └── publish-to-github.py   # Python
└── templates/
    ├── threejs-scene.html
    ├── plotly-3d-scatter.py
    └── blender-glb.py
```
