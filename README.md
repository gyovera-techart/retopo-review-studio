# Retopo Review Studio — v0.1.1
A lightweight mobile-first mesh review viewer for technical artists. Three.js r170, WebGL 2, progressive web app. Experimental release; Android and offline behavior not yet validated.

## Features
Local OBJ/JSON import, original polygon edges, orbit/pinch/pan, surface toggle, synthetic demo and PNG capture. No uploads, analytics or accounts. No direct BLEND support. OBJ concave polygons may triangulate incorrectly; Blender JSON exports explicit display triangles. Comparison and annotations are planned, not implemented.

## Deploy
Upload all files including `.github/workflows/pages.yml` to the main branch. In Settings → Pages select **GitHub Actions** as source (not Deploy from a branch). Run the Deploy viewer to GitHub Pages workflow manually if necessary. The workflow downloads pinned Three.js 0.170.0 from npm and includes its MIT license in the deployed site. No custom credentials required. First online visit is necessary; verify offline after reload. For local testing, obtain the same npm package and copy build/three.module.js into vendor/ before serving over localhost.

## Blender
Save the master file, select a mesh and run export_blender.py in Blender. It exports base mesh world coordinates converted to Y-up, original faces and edges, and display triangles into a new JSON file. Keep exports private; do not commit them. The viewer does not edit geometry. Limits: 20 MiB, 300k vertices/faces, 1.2M corners; actual mobile performance varies.

## Privacy and licensing
The deployed viewer reads selected files locally. Hosting requests are handled by GitHub Pages; no external runtime CDN is used. Three.js is MIT licensed. No license for the original application code is granted here; the repository owner should select a license before offering reuse. No private models or production documents included.

## v0.2.0 — Screen-space annotations
Enter Annotate mode after framing the model. Draw, add arrows or short text, undo or clear, and export a composited PNG. Camera and display changes are blocked while marks exist. Resizing clears marks to avoid misalignment. Save before rotating the device or leaving the page. Marks are temporary, local, and not attached to mesh vertices. No uploads or accounts.
