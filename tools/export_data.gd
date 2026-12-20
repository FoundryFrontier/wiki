extends SceneTree
## Prints game data as JSON so the wiki can be generated from the real definitions.
func _initialize() -> void:
	var out := {"buildings": {}, "enemies": {}, "tile": Defs.TILE}
	for id in Defs.BUILDINGS:
		out.buildings[id] = Defs.BUILDINGS[id]
	for id in Defs.ENEMY:
		var e: Dictionary = Defs.ENEMY[id].duplicate()
		e["col"] = "#" + (e["col"] as Color).to_html(false)
		out.enemies[id] = e
	print("@@JSON@@" + JSON.stringify(out) + "@@END@@")
	quit()
