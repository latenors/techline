"""Check the standalone theme with Python 3."""
import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
manifest = json.loads((root / "manifest.json").read_text())
versions = json.loads((root / "versions.json").read_text())
assert manifest["name"] == "Techline" and manifest["author"] == "Weylan"
assert versions[manifest["version"]] == manifest["minAppVersion"]
css = (root / "theme.css").read_text()
assert len(css.encode("utf-8")) < 200_000
assert not re.search(r"@font-face|@import|data:font/|Techline (?:Sans|Display|Mono)", css, re.I)
assert "--font-interface-theme:system-ui" in css
assert "--font-monospace-theme:ui-monospace" in css
assert css.count("/* Third-party notices and acknowledgments") == 1
assert not re.search(r"[/]Users/|[\u4e00-\u9fff]", css)
cover = (root / "screenshots/screenshot.png").read_bytes()
assert "data:image/webp" not in css and ".community-item-screenshot.mod-unavailable" not in css
assert "Copyright (c) 2025 Hugeicons" in css and "/* @settings" in css
assert cover.startswith(b"\x89PNG\r\n\x1a\n")
icons = re.findall(r'(--[\w-]+):url\("data:image/svg\+xml,', css)
for key in set(icons):
    assert re.search(r"var\(" + re.escape(key) + r"[,)]", css), key
assert (root / "LICENSE").read_bytes() == (root / "LICENSES/MIT.txt").read_bytes()
assert "MIT OR Apache-2.0" in (root / "NOTICE").read_text()
assert int.from_bytes(cover[16:20], "big") == 512
assert int.from_bytes(cover[20:24], "big") == 288
for link in re.findall(r"\]\(([^)]+)\)", (root / "README.md").read_text()):
    if not link.startswith("https://"):
        assert (root / link.split("#")[0]).exists(), link
print("Techline", manifest["version"], "passed")

# Keep the standalone example portable, including after the file is renamed.
showcase = (root / "examples/Showcase.md").read_text()
assert not re.search(r"[\u3400-\u9fff]|/Users/|file://|obsidian://", showcase)
sections = re.findall(r"^## (.+)$", showcase, re.M)
assert sections[0] == "Contents" and len(sections[1:]) == 11
assert re.findall(r"^- \[\[#([^|]+)\|[^\]]+\]\]$", showcase, re.M) == sections[1:]
headings = re.findall(r"^#{1,3} (.+)$", showcase, re.M)
assert len(set(headings)) == len(headings)
assert showcase.count("\n### ") == 49
assert "> [!table-footer]" in showcase and '[data-callout="table-footer"]' in css
for target in re.findall(r"\[\[([^|\]]+)", showcase):
    assert target.startswith("#")
    if target.startswith("#^"):
        assert showcase.count(" " + target[1:] + "\n") == 1
    else:
        assert target[1:] in headings, target
blocks = re.findall(r"^```(techline[\w-]*)\n([\s\S]*?)\n```$", showcase, re.M)
assert len(blocks) == 10
assert {src for kind, src in blocks if kind == "techline-preview"} == {
    "tasks", "stages", "dialogue", "callouts", "faq"
}
assert {src for kind, src in blocks if kind == "techline"} == {
    "leaderboard", "cohort-table", "streak-peek-card"
}
forms = [json.loads(src) for kind, src in blocks if kind == "techline-confirm"]
assert len(forms) == 2 and forms[1]["mode"] == "manual"
assert forms[0]["options"][forms[0]["result"]["choice"]]["title"] == forms[0]["result"]["selected"]
assert "raw.githubusercontent.com/latenors/techline/main/examples/Showcase.md" in (root / "README.md").read_text()
print("Showcase passed")
