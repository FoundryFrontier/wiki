# Logistics

Everything physical in Foundry Frontier moves. Items never teleport between machines.

## Drills

A drill is 2x2. It counts the ore tiles under it and mines the most common ore. It stores up to 10 items and pushes them into any adjacent building that accepts them, rotating between outputs.

## Conveyors

Conveyors carry up to 4 items. Items keep a minimum gap, queue up when the belt is blocked, and are only handed on when the next building accepts them. A conveyor will not accept an item from the tile it faces. Placing a conveyor on top of another one rotates it instead of replacing it.

## Routers

A router holds one item, waits a very short moment, then sends it to the next neighbour in rotation. It never sends the item back to where it came from.

## Core

The core accepts every item from any side and adds it to your shared inventory.

## Common problems

- **Belt stops moving:** the end of the line has no building that accepts the item (for example, a full gun).
- **Gun has no ammo:** only copper works, and it must arrive by conveyor or router.
- **Drill produces nothing:** it is not touching an ore tile, or its output has no neighbour to push into.
