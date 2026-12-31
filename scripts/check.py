"""Check the standalone theme with Python 3."""
import base64
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text())
versions = json.loads((root / "versions.json").read_text())
assert manifest["name"] == "Techline" and manifest["author"] == "Weylan"
assert versions[manifest["version"]] == manifest["minAppVersion"]
css = (root / "theme.css").read_text()
assert css.count("@font-face") == 3 and "@import" not in css
assert css.count("/* Third-party notices and acknowledgments") == 1
assert not re.search(r"[/]Users/|[\u4e00-\u9fff]", css)
cover = (root / "screenshots/screenshot.png").read_bytes()
fallback = re.search(r"data:image/webp;base64,([A-Za-z0-9+/=]+)", css)
assert fallback
webp = base64.b64decode(fallback[1], validate=True)
assert webp[:4] == b"RIFF" and webp[8:12] == b"WEBP"
assert int.from_bytes(webp[4:8], "little") + 8 == len(webp)
if webp[12:16] == b"VP8X":
    size = tuple(int.from_bytes(webp[i:i+3], "little") + 1 for i in (24, 27))
else:
    assert webp[12:16] == b"VP8 "
    size = tuple(int.from_bytes(webp[i:i+2], "little") & 0x3fff for i in (26, 28))
assert size == (512, 288)
assert (root / "LICENSE").read_bytes() == (root / "LICENSES/MIT.txt").read_bytes()
assert "MIT OR Apache-2.0" in (root / "NOTICE").read_text()
assert int.from_bytes(cover[16:20], "big") == 512
assert int.from_bytes(cover[20:24], "big") == 288
for link in re.findall(r"\]\(([^)]+)\)", (root / "README.md").read_text()):
    if not link.startswith("https://"):
        assert (root / link.split("#")[0]).exists(), link
print("Techline", manifest["version"], "passed")
