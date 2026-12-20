# Defense and waves

## Guns

A gun fires at the nearest enemy within 5 tiles. It holds up to 20 ammo, takes 2 ammo per delivered copper item, and fires every 0.35 seconds. Its ammo bar shows how much is left and turns red when empty.

## Enemies

Enemies spawn at random map edges and walk straight toward your core. If a building is within their reach on the way, they stop and attack it. See [Enemies](../reference/enemies.md) for stats.

| Type | Appears from |
|---|---|
| Grunt | Wave 1 |
| Fast | Wave 3 |
| Heavy | Wave 6 |
| Boss | Every 5th wave |

## Wave schedule

- The first wave arrives 75 seconds after you start a Normal game.
- After that, the gap is `max(25, 45 - wave)` seconds, so waves come faster as the game goes on.
- Wave `n` spawns `3 + 2n` enemies, one every 0.8 seconds.
- Every enemy has `1 + 0.12 x n` times its base health.

## Rewards (Normal mode)

Clearing a wave gives `10 + 5n` copper. Each kill drops 1 copper, and a boss drops 25.

## Losing

If your core is destroyed in Normal mode, the run ends. In Sandbox the core cannot be destroyed.
