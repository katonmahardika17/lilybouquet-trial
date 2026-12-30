# Lily Bouquet — Interactive Web Viewer (V2)

This project keeps the original Python/NumPy/Pygame artwork renderer and adds a responsive browser viewer.

## Browser features
- Automatic slow **2D rotation** of the rendered artwork.
- Drag with mouse or touch to change its angle.
- Zoom slider, plus/minus buttons, and mouse-wheel zoom.
- Responsive contain layout so the full portrait image fits instead of being cropped.
- Download the rendered PNG.

**Limitation:** the bouquet is still rendered by the original Python script as one PNG. The browser rotates that complete 2D image; it is not a true 3D model, and the butterfly wings are not independently animated. True 3D rotation / independent butterfly animation requires a separate 3D or per-part rendering implementation.

## Run locally (VS Code)
1. Install Python 3.11.
2. Open this folder in VS Code terminal.
3. Run `python -m venv .venv`.
4. Activate: Windows PowerShell `.venv\\Scripts\\Activate.ps1`; macOS/Linux `source .venv/bin/activate`.
5. Run `pip install -r requirements.txt`.
6. Run `python render.py` (creates `public/lily.png`; first render may take time and needs CPU/RAM).
7. Run `python -m http.server 8000`.
8. Open `http://localhost:8000/public/`.

## Publish on Render
1. Create a GitHub repository and upload the contents of this folder.
2. In Render, choose **New + → Blueprint** and connect the repository.
3. Confirm the static-site service from `render.yaml`.
4. After successful build, Render displays the public URL.

The package does not itself publish a live website.
