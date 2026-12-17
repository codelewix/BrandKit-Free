"""Structural delivery gate; Python 3.10+, standard library only."""
import json
import sys
from pathlib import Path

def validate(root):
    root = Path(root).resolve()
    data = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    errors = []
    def check_file(name):
        if not isinstance(name, str) or not name:
            errors.append("Missing file path")
            return
        p = (root / name).resolve()
        if Path(name).is_absolute() or not p.is_relative_to(root) or not p.is_file() or not p.stat().st_size:
            errors.append("Invalid or empty file: " + name)
    for key in ("approval", "visual_review"):
        if data.get(key) != "approved":
            errors.append(key + " not approved")
    if data.get("status") != "complete":
        errors.append("Delivery not marked complete")
    for key in ("strategy", "logo", "palette", "typography", "guide", "provenance"):
        files = data.get("deliverables", {}).get(key, [])
        if not isinstance(files, list) or not files:
            errors.append("Missing category: " + key)
        else:
            for name in files:
                check_file(name)
    fonts = data.get("fonts", [])
    if not fonts:
        errors.append("Missing fonts")
    for font in fonts:
        if not font.get("family") or not font.get("source"):
            errors.append("Missing font provenance")
        if font.get("redistributable") is True:
            if not font.get("files"):
                errors.append("Missing redistributable font files")
            for name in font.get("files", []):
                check_file(name)
            check_file(font.get("license_file"))
        elif font.get("redistributable") is not False or not font.get("restriction"):
            errors.append("Missing font license restriction")
    def luminance(hex_color):
        if len(hex_color) != 7 or not hex_color.startswith("#"):
            raise ValueError("Expected #RRGGBB")
        rgb = [int(hex_color[i:i+2], 16)/255 for i in (1,3,5)]
        rgb = [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in rgb]
        return sum(a*b for a,b in zip(rgb, (.2126,.7152,.0722)))
    pairs = data.get("contrast", [])
    if not pairs:
        errors.append("Missing contrast pairs")
    for pair in pairs:
        a,b = sorted([luminance(pair["foreground"]), luminance(pair["background"])])
        if (b+.05)/(a+.05) < (3 if pair.get("large_text") is True else 4.5):
            errors.append("Insufficient text contrast")
    return errors

if __name__ == "__main__":
    try:
        errors = validate(sys.argv[1])
    except (OSError, ValueError, TypeError, KeyError, IndexError, AttributeError) as exc:
        errors = [str(exc)]
    for error in errors:
        print("FAIL:", error)
    if not errors:
        print("PASS: structural checks only")
    sys.exit(1 if errors else 0)
