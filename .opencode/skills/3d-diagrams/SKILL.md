---
name: 3D Diagrams
description: Create 3D diagrams (Three.js, Plotly, Blender/GLTF) and publish them to GitHub / GitHub Pages
---

# 3D Diagrams skill

Use this skill when you need to create a 3D diagram — for example software architecture, 3D data visualizations, scenes, or interactive 3D graphics — and publish the result on GitHub so others can view it.

## When to use

- You need an interactive 3D scene on the web (best for sharing).
- You need a 3D data visualization (scatter, surface, mesh, volume).
- You need a 3D model file that GitHub can render in its built-in model viewer.
- You need to publish the diagram to GitHub and get a public URL.

## Recommended tools by goal

| Goal | Tool | Output | Best for |
|------|------|--------|----------|
| Interactive 3D scene on the web | Three.js + HTML | `.html` | Sharing via GitHub Pages |
| 3D data visualization | Plotly (Python or JS) | `.html` / `.png` | Scientific / data 3D plots |
| 3D model for GitHub's viewer | Blender → glTF/GLB | `.glb` / `.gltf` | GitHub's built-in 3D model viewer |
| Static 3D chart image | matplotlib (Python) / Plotly static | `.png` / `.svg` | READMEs and docs |

## Standard workflow

1. **Pick the tool and format** from the table above.
2. **Write the diagram code.** Adapt a template from `templates/` instead of starting from blank:
   - `templates/threejs-scene.html` — spinning 3D scene (cube, axes, grid, orbit controls).
   - `templates/plotly-3d-scatter.py` — 3D scatter plot you can edit.
3. **Render locally and verify.** Open the HTML in a browser, or run the Python script and inspect the output image/HTML.
4. **Publish to GitHub** (see section below) so the diagram has a public URL.
5. **Share the URL** (GitHub Pages URL for HTML; raw/raw.githack or repo file URL for models/images).

## Publishing to GitHub

Prerequisites:
- Git installed.
- GitHub CLI (`gh`) installed and authenticated (`gh auth login`).

Run:

```bash
scripts/publish-to-github.sh <repo-name> [diagram-file...]
```

What it does:
1. Creates a new public GitHub repository named `<repo-name>`.
2. Initializes git, stages the listed diagram files, commits, and pushes to `main`.
3. Enables GitHub Pages from the `main` branch (so HTML diagrams get a public URL).
4. Prints the repository URL and the GitHub Pages URL.

If you prefer not to use `gh`, do the same steps manually on GitHub.com: create repository → upload files → Settings → Pages → Branch: main → Save.

## Notes for models

- Prefer **Three.js HTML** when the user wants something interactive and shareable.
- Prefer **Plotly HTML/PNG** when the diagram is data-driven.
- Prefer **GLB** when the user wants a downloadable 3D model GitHub can preview inline.
- Always render and verify locally before publishing.
- Never commit secrets or API keys alongside a diagram.

## Templates directory

`templates/` contains copy-and-paste starters. Treat them as starting points and modify colors, geometry, data, and labels to match the user's request.
