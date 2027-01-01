# Retopo Review Studio — v0.3.1

A mobile-first, local mesh review tool for technical artists. Review topology, UVs and textures, annotate a view and export visual feedback without uploading production assets.

![Retopo Review Studio — desktop and mobile workflow showcase](retopo-review-studio-showcase.png)

*Showcase based on original application captures. Robot head generated with Pixel3D; optimized for mesh review. The model and textures are not distributed with this repository.*

[Launch the live viewer](https://gyovera-techart.github.io/retopo-review-studio/)

## Video demonstration

See the real application workflow: OBJ import, 3D navigation, quad topology, UV seams and layout, textures, annotations and screenshot export.

[**Download horizontal demonstration (16:9)**](https://github.com/gyovera-techart/retopo-review-studio/releases/download/v0.3.1/Retopo_Review_Studio_Portfolio_16x9.mp4) · [Download vertical demonstration (9:16)](https://github.com/gyovera-techart/retopo-review-studio/releases/download/v0.3.1/Retopo_Review_Studio_Portfolio_9x16.mp4)

[View release assets](https://github.com/gyovera-techart/retopo-review-studio/releases/tag/v0.3.1)

Produced by Vertex AI Studio.

## Quick start
Download `index.html` and open it in a WebGL 2-capable browser. The standalone build includes Three.js r187 and a synthetic demo; no build or runtime CDN is required. The current interface is in Spanish. On mobile, local HTML handling depends on the browser and file provider.

## Features
- Local OBJ and JSON mesh import; original polygon edges and surface display.
- Orbit, zoom and pan; UV seams and 2D UV layout.
- Local PNG, JPEG and WebP texture assignment by material group, with alpha cutout.
- Screen-space pen, arrow and text annotations; PNG capture with marks.

## Architecture
`index.html` is the original self-contained HTML/CSS/JavaScript source and distribution. Three.js provides WebGL rendering; browser file APIs load user-selected files and canvas handles annotation and capture. The historical Blender exporter writes base-mesh geometry JSON, not UVs or textures; use OBJ with UVs for textured review. The previous PWA implementation is retained in `legacy/v0.2.0/` for reference only and requires its historical Three.js dependency.

## Deployment
Enable GitHub Pages with GitHub Actions as the source, then manually run the Deploy standalone viewer workflow. The hosted build is the standalone HTML; offline use is supported by downloading the file, not by a newly validated service worker. Existing installations of the older PWA may need to be removed or their site data cleared before switching versions.

## Validation and limitations
The owner reports validating v0.3.1 on their equipment. Historical tests exercised geometry parsing and PNG/JPEG/WebP decoding with simulated Android file-provider APIs. The original HTML passed byte-integrity and JavaScript syntax checks. Independent browser rendering was blocked by the test environment's WebGL context failure. No new physical-device or hosted deployment validation is claimed. No direct BLEND import, mesh editing, or persistent mesh-attached annotations. Performance depends on device and mesh complexity.

## Privacy and licensing
Selected files are processed locally. No production models, textures or internal test evidence are distributed. The embedded Three.js MIT notice is retained in the HTML. The original application code is licensed under the [MIT License](LICENSE). Third-party notices remain applicable. Private production assets and unrelated projects are not included or licensed by this repository.
