# 3D Diagrams Skill — Quick Start

Create a 3D diagram and publish it on GitHub. Works with any AI agent.

## 1. Copy a template

Pick one from `templates/` and edit the marked sections:

- `templates/threejs-scene.html` — interactive 3D scene (Three.js)
- `templates/plotly-3d-scatter.py` — 3D data visualization (Plotly)
- `templates/blender-glb.py` — 3D model for GitHub's viewer (Blender → GLB)

## 2. Render locally

- HTML: open in a browser.
- Python: `python templates/plotly-3d-scatter.py`

## 3. Publish to GitHub

Pick the script for your OS:

| OS | Command |
|----|---------|
| Linux / macOS / Git Bash | `bash scripts/publish-to-github.sh <repo-name> <file...>` |
| Windows PowerShell | `.\scripts\publish-to-github.ps1 <repo-name> <file...>` |
| Any (Python) | `python scripts/publish-to-github.py <repo-name> <file...>` |

Requires: `git`, `gh` (GitHub CLI, `gh auth login`).

## 4. Share the URL

The script prints the repository URL and the GitHub Pages URL. Share that link.

## Manual fallback (no `gh`)

Create repo on GitHub.com → upload files → Settings → Pages → Branch: main → Save.
