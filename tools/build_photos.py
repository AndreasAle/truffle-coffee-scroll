"""Rebuild photos.js from images/*.jpg (run from the project root)."""
import base64
from pathlib import Path

root = Path(__file__).resolve().parent.parent
parts = []
for name in ("latte", "beans", "v60", "pour"):
    data = base64.b64encode((root / "images" / f"{name}.jpg").read_bytes()).decode()
    parts.append(f"{name}:'data:image/jpeg;base64,{data}'")
(root / "photos.js").write_text("window.PHOTOS={" + ",".join(parts) + "};\n")
