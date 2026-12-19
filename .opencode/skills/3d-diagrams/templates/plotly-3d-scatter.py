#!/usr/bin/env python3
"""
templates/plotly-3d-scatter.py
Part of the "3D Diagrams" skill.

Generates an interactive 3D scatter plot (HTML) and a static PNG.

Prerequisites:
    pip install plotly kaleido   # kaleido needed for static PNG export

Usage:
    python templates/plotly-3d-scatter.py
"""

import numpy as np
import plotly.graph_objects as go

# ---------------------- EDIT HERE ----------------------
N_POINTS = 200
TITLE = "3D Scatter Diagram"
# ---------------------- EDIT HERE ----------------------

t = np.linspace(0, 6 * np.pi, N_POINTS)
x = np.sin(t) + np.random.normal(0, 0.1, N_POINTS)
y = np.cos(t) + np.random.normal(0, 0.1, N_POINTS)
z = t + np.random.normal(0, 0.5, N_POINTS)
colors = t

fig = go.Figure(data=[go.Scatter3d(
    x=x, y=y, z=z,
    mode='markers',
    marker=dict(size=4, color=colors, colorscale='Viridis', opacity=0.8),
)])

fig.update_layout(
    title=TITLE,
    scene=dict(xaxis_title='X', yaxis_title='Y', zaxis_title='Z', bgcolor='rgba(0,0,0,0)'),
    margin=dict(l=0, r=0, b=0, t=40),
)

fig.write_html("plotly-3d-scatter.html", include_plotlyjs="cdn")
print("Wrote plotly-3d-scatter.html")

try:
    fig.write_image("plotly-3d-scatter.png", width=900, height=700, scale=2)
    print("Wrote plotly-3d-scatter.png")
except Exception as exc:
    print(f"Skipped PNG export: {exc}")
