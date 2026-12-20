#!/usr/bin/env python3
"""Generates docs/reference/*.md from the real game data (like Mindustry's WikiGen).
Usage: python3 tools/gen_wiki.py /path/to/godot /path/to/foundry-project"""
import json, subprocess, sys, pathlib
godot, project = sys.argv[1], sys.argv[2]
raw = subprocess.run([godot, "--headless", "--path", project, "--script", str(pathlib.Path(__file__).parent / "export_data.gd")],
                     capture_output=True, text=True).stdout
data = json.loads(raw.split("@@JSON@@")[1].split("@@END@@")[0])
T = data["tile"]; docs = pathlib.Path(__file__).parent.parent / "docs" / "reference"
docs.mkdir(parents=True, exist_ok=True)

def cost(c): return ", ".join(f"{v} {k}" for k, v in c.items()) or "free (placed at start)"
rows = ["# Buildings", "", "_This page is generated from `defs.gd`. Do not edit it by hand._", "",
        "| Building | Category | Size | Cost | HP | Notes |", "|---|---|---|---|---|---|"]
notes = {"conveyor": "Rotatable. Carries up to 4 items per tile.", "router": "Passes items to any neighbour except the source.",
         "drill": "Mines the ore under it. Needs at least one ore tile.", "gun": "Needs copper ammo delivered by conveyor.",
         "core": "Stores everything. If it dies in Normal mode, the run ends."}
for i, b in data["buildings"].items():
    rows.append(f"| {b['name']} | {b['cat'] or '-'} | {b['size']}x{b['size']} | {cost(b['cost'])} | {int(b['hp'])} | {notes.get(i,'')} |")
(docs / "buildings.md").write_text("\n".join(rows) + "\n")

rows = ["# Enemies", "", "_This page is generated from `defs.gd`. Base stats are before wave scaling._", "",
        "| Enemy | HP | Speed (px/s) | Damage | Range (px) | Size | Colour |", "|---|---|---|---|---|---|---|"]
for i, e in data["enemies"].items():
    rows.append(f"| {i.capitalize()} | {e['hp']:.0f} | {e['sp']:.0f} | {e['dmg']:.0f} per 0.8 s | {e['rng']:.0f} | r{e['r']:.0f} | `{e['col']}` |")
rows += ["", f"One tile is {T} px. Multiply HP by `1 + 0.12 x wave` to get the real value."]
(docs / "enemies.md").write_text("\n".join(rows) + "\n")
print("wrote reference pages")
