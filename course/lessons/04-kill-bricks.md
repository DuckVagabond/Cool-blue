# Lesson 4: Your first script — kill bricks

**Goal:** Make a part that resets any player who touches it.
**Time:** 20 minutes

## 1. Make the brick
1. Insert a Part in your obby (a lava strip between platforms works well).
2. Set **Anchored** on, **Color** to red or orange, **Material** to Neon.
3. Rename it `KillBrick`.

## 2. Add the script
1. Hover over `KillBrick` in Explorer, click **+**, choose **Script**.
2. Delete the default line and paste this (also in `kit/luau/kill_brick.server.lua`):

```lua
local part = script.Parent

part.Touched:Connect(function(hit)
	local humanoid = hit.Parent and hit.Parent:FindFirstChildOfClass("Humanoid")
	if humanoid and humanoid.Health > 0 then
		humanoid.Health = 0
	end
end)
```

## 3. How it works
- `script.Parent` is the part the script sits inside.
- `Touched` fires when anything touches the part.
- `hit` is the piece that touched it, e.g. a player's foot.
- `hit.Parent` is the character model; a character contains a **Humanoid**.
- Setting `Health = 0` resets the player.
- The `humanoid.Health > 0` check stops it firing again on a character that's already dead.

## 4. Test
Press **Play** and walk onto the brick. You should reset at your spawn.

## 5. Make more
Select `KillBrick`, press **Ctrl+D** to copy it. The script is copied too, so you can place it anywhere. Use them for lava pits, spinning hazards, and gap-filling floors.

## 6. Experiment (use AI)
Ask your AI: *"Change this script so it only deals 25 damage and flashes red when touched. Keep it Luau and explain the changes."*

## Checkpoint ✅
- [ ] A KillBrick that resets you
- [ ] At least 3 kill bricks placed in your obby
- [ ] You can explain what `Touched` does in your own words

## Stuck?
- *Nothing happens:* the script must be a **Script** (not LocalScript) and a **child of the part**. Check Output for red errors.
- *You walk through it without dying:* make sure **CanTouch** is on and the part is Anchored in the place you walk.
- *Script does nothing:* check the script is not **Disabled** in Properties.
