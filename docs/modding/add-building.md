# Adding a building

Buildings are data-driven. To add one called `smelter`, follow these steps in the Godot project.

1. **Define it** in `scripts/core/defs.gd` inside `BUILDINGS`:

```gdscript
"smelter": {"name": "Smelter", "kind": "smelter", "cost": {"copper": 30, "lead": 10},
            "hp": 120, "size": 2, "rotates": false, "cat": "Production"},
```

2. **Write its behaviour** in `scripts/buildings/smelter.gd`. Extend `Building` and override `can_accept`, `accept_item`, `update` and `_draw`.
3. **Register it** in `spawn_building()` in `scripts/core/main.gd` by adding a `match` case for its `kind`.
4. **Add a category** to `Defs.CATS` if it is new, and an icon case in `_icon()` in `scripts/ui/ui.gd`.
5. **Regenerate the wiki** with `python3 tools/gen_wiki.py <godot> <project>`.
6. **Run the smoke test:** `godot --headless --path . --script tests/smoke.gd`.

Rules of thumb: never move items without going through `accept_item`, keep per-frame work cheap, and do not put building logic in `main.gd`.
