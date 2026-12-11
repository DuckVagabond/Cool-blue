# Lesson 5: Checkpoints

**Goal:** When a player touches a checkpoint, they respawn there after falling or dying.
**Time:** 25 minutes

## 1. The idea
Roblox lets you set a player's respawn spot with `player.RespawnLocation`. It must be a **SpawnLocation** object. So each checkpoint is a SpawnLocation with a small script.

## 2. Make a checkpoint
1. Insert a **SpawnLocation** (Model tab > Spawn) at the end of Stage 1.
2. Properties: **Anchored** on, **Neutral** on, and set **Duration** to `0` if you don't want the spawn force field.
3. Rename it `Checkpoint1`.

## 3. Add the script
Add a **Script** inside the checkpoint and paste:

```lua
local Players = game:GetService("Players")
local checkpoint = script.Parent

checkpoint.Touched:Connect(function(hit)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if player and player.RespawnLocation ~= checkpoint then
		player.RespawnLocation = checkpoint
	end
end)
```

## 4. How it works
- `GetPlayerFromCharacter` turns a touching body part into the right player (or `nil` if it wasn't a player).
- We only set `RespawnLocation` if it isn't already this checkpoint.
- On respawn, Roblox places the player at their `RespawnLocation`.

## 5. Duplicate for every stage
Copy the checkpoint (Ctrl+D) and place one at the end of each stage. Rename them `Checkpoint2`, `Checkpoint3`, etc.

## 6. Test
Play, touch Checkpoint1, walk onto a kill brick, and confirm you respawn at Checkpoint1, not the start.

## 7. Improve it with AI
Ask: *"Add a short sound and a 'Checkpoint reached!' message to this script."* (Prompt #32 gives a reusable toast UI.)

## Checkpoint ✅
- [ ] 4+ checkpoints in your obby
- [ ] Dying sends you to the last checkpoint touched
- [ ] You can explain what `RespawnLocation` does

## Stuck?
- *You still respawn at the start:* make sure the checkpoint is a **SpawnLocation**, not a plain Part, and the script is a child of it.
- *Multiple spawn points pick randomly:* that's normal at the start; once `RespawnLocation` is set it takes priority.
- *Nothing happens at all:* look in Output for red errors.
