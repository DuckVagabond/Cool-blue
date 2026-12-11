-- Put inside a Part named "Coin" (Script, not LocalScript). Needs leaderstats script running.
-- Gives 1 coin on touch, hides for 5 seconds, then respawns.

local coin = script.Parent
local Players = game:GetService("Players")

local VALUE = 1
local RESPAWN_SECONDS = 5
local active = true

coin.Touched:Connect(function(hit)
	if not active then
		return
	end
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	if not player then
		return
	end
	local stats = player:FindFirstChild("leaderstats")
	local coins = stats and stats:FindFirstChild("Coins")
	if not coins then
		return
	end

	active = false
	coins.Value += VALUE
	coin.Transparency = 1
	coin.CanTouch = false

	task.wait(RESPAWN_SECONDS)

	coin.Transparency = 0
	coin.CanTouch = true
	active = true
end)
