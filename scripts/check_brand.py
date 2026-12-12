"""Check the personal brand references and production assets with Python 3."""
import json
import re
import struct
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
errors = []


def check(condition, message):
    if not condition:
        errors.append(message)


def read(path):
    return (ROOT / path).read_text(encoding="utf-8")


def luminance(color):
    rgb = [component / 255 for component in bytes.fromhex(color[1:])]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in rgb]
    return sum(c * coefficient for c, coefficient in zip(linear, (0.2126, 0.7152, 0.0722)))


brand = json.loads(read("assets/brand.json"))
colors = brand["palette"]
css = read("assets/tokens.css")
font_css = read("assets/fonts.css")
swatches = ET.fromstring(read("assets/palette.svg"))
check([r.get("fill") for r in swatches.iter("{http://www.w3.org/2000/svg}rect")]
      == list(colors.values()), "Swatches differ from the palette")

docs = [ROOT / "README.md", ROOT / "SKILL.md", *sorted((ROOT / "references").glob("*.md"))]
for path in docs:
    for link in re.findall(r"\]\(([^)]+)\)", path.read_text(encoding="utf-8")):
        if link.startswith(("https://", "#")):
            continue
        target = (path.parent / link.split("#")[0]).resolve()
        check(ROOT in target.parents and target.is_file(), f"{path.name} has a broken link to {link}")

for path in ("README.md", "SKILL.md", "references/identity-lock.md", "references/arabic.md"):
    text = read(path)
    for value in (brand["version"], *brand["name"].values(), brand["framework"]):
        check(value in text, f"{path} is missing {value}")
for path in ("references/channel-rules.md", "references/arabic.md"):
    lines = read(path).splitlines()
    for value in (brand["aiSocialDisclosure"], brand["handle"]):
        check("> " + value in lines, f"{path} has a different footer for {value}")

for prop in brand["properties"].values():
    link = "[{display}]({url})".format(**prop)
    for path in ("references/identity-lock.md", "references/arabic.md"):
        if prop.get("verifyBeforeUse"):
            check(prop["display"] in read(path) and prop["catalogueFallback"] in read(path),
                  f"Missing property or fallback in {path} for {link}")
        else:
            check(link in read(path), f"Missing property in {path} for {link}")

for name, color in colors.items():
    check(re.fullmatch(r"#[0-9A-F]{6}", color), f"Invalid color for {name}")
    check(f"--mb-{name}: {color};" in css, f"CSS mismatch for {name}")
    for path in ("SKILL.md", "references/arabic.md", "references/color-and-type.md"):
        check(color in read(path), f"{color} missing from {path}")
    for ground in ("ink", "paper"):
        if ground == name:
            continue
        low, high = sorted((luminance(color), luminance(colors[ground])))
        ratio = (high + 0.05) / (low + 0.05)
        row = next((line for line in read("references/color-and-type.md").splitlines()
                    if color in line and line.startswith("|")), "")
        cell = row.split("|")[-3 if ground == "ink" else -2] if row else ""
        check(f"{ratio:.2f}∶1" == cell.strip(), f"Contrast table mismatch for {name} on {ground}")
        if ground == ("paper" if name in ("ink", "border") else "ink"):
            check(ratio >= 4.5, f"Insufficient contrast for {name} on {ground}")

check(len(brand["font"]["files"]) == 3, "Check the three production font weights")
for weight, path in brand["font"]["files"].items():
    data = (ROOT / path).read_bytes()
    check(data[:4] == b"\x00\x01\x00\x00", f"Invalid TrueType header in {path}")
    count = struct.unpack_from(">H", data, 4)[0]
    tables = {tag: offset for tag, _, offset, _ in
              struct.iter_unpack(">4sIII", data[12:12 + count * 16])}
    check({b"cmap", b"GSUB", b"GPOS", b"OS/2"} <= tables.keys(), f"Missing font table in {path}")
    if b"OS/2" in tables:
        actual = struct.unpack_from(">H", data, tables[b"OS/2"] + 4)[0]
        check(actual == int(weight), f"Wrong weight in {path}")
    face = next((rule for rule in font_css.split("}") if Path(path).name in rule), "")
    check(f"font-weight: {weight};" in face and path[7:] in face, f"Font CSS mismatch for {path}")


check("SIL OPEN FONT LICENSE" in read("assets/fonts/OFL.txt"), "Check the Plex license")
if errors:
    raise SystemExit("\n".join(errors))
print("Brand files, internal links, font weights and contrast table passed.")
