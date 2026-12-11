#!/usr/bin/env python3
"""Builds moonlit.tdesktop-theme: the colours (theme/colors.template with its roles filled in)
plus the still sky picture. `--follow-selene` takes the colours from Selene's palette.json
(~/.config/selene/palette.json) instead of the fixed Lunaris ones; the sky picture stays as it is."""
import json, re, sys, zipfile
from pathlib import Path

root = Path(__file__).resolve().parent.parent
LUNARIS = dict(bg="#0B0E20", bar="#10142B", panel="#171B38", raise_="#2A2D58", label="#8E93B5", soft="#CFD1E6",
               text="#F1EADB", accent="#E3B866", fill="#E3B866", on="#1A1530", rose="#E59AAE", link="#A9A6FF")

def selene():
    p = json.loads((Path.home() / ".config/selene/palette.json").read_text())
    if p.get("version") != 1:
        sys.exit("Selene's palette file has a version this script does not know. Nothing was built.")
    t = p["tokens"]
    return dict(bg=t["void"], bar=t["midnight"], panel=t["indigo"], raise_=t["nebula"], label=t["astral"], soft=t["starlight"],
                text=t["moonstone"], accent=p["accent"], fill=p["accent"], on=t["void"], rose=t["rose"], link=t["crystal"])

roles = selene() if "--follow-selene" in sys.argv else LUNARIS
roles = {k.rstrip("_"): v for k, v in roles.items()}
for k, v in roles.items():
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", v):
        sys.exit(f"Colour for {k} is not a plain #rrggbb value. Nothing was built.")
text = re.sub(r"\{(\w+)\}", lambda m: roles[m.group(1)], (root / "theme/colors.template").read_text())
out = root / "moonlit.tdesktop-theme"
tmp = out.with_suffix(".tmp")
with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
    # Fixed dates, so building twice gives the same file.
    for name, data in (("colors.tdesktop-theme", text.encode()), ("background.jpg", (root / "theme/background.jpg").read_bytes())):
        info = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0)); info.compress_type = zipfile.ZIP_DEFLATED
        z.writestr(info, data)
tmp.replace(out)
print(f"{out.name} built ({'Selene colours' if '--follow-selene' in sys.argv else 'Lunaris colours'}).")
