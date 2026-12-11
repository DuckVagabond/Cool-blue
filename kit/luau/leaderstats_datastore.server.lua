-- Put in ServerScriptService.
-- Creates a "Coins" leaderboard stat and saves/loads it per player.
-- To test saving in Studio: publish the game, then File > Experience Settings > Security > enable "Enable Studio Access to API Services".

local Players = game:GetService("Players")
local DataStoreService = game:GetService("DataStoreService")

local store = DataStoreService:GetDataStore("PlayerData_v1")

local function setup(player: Player)
	local folder = Instance.new("Folder")
	folder.Name = "leaderstats"

	local coins = Instance.new("IntValue")
	coins.Name = "Coins"
	coins.Parent = folder
	folder.Parent = player

	local ok, data = pcall(function()
		return store:GetAsync(tostring(player.UserId))
	end)
	if ok and typeof(data) == "number" then
		coins.Value = data
	elseif not ok then
		warn("Load failed for " .. player.Name .. ": " .. tostring(data))
	end
end

local function save(player: Player)
	local stats = player:FindFirstChild("leaderstats")
	local coins = stats and stats:FindFirstChild("Coins")
	if not coins then
		return
	end
	local ok, err = pcall(function()
		store:SetAsync(tostring(player.UserId), coins.Value)
	end)
	if not ok then
		warn("Save failed for " .. player.Name .. ": " .. tostring(err))
	end
end

Players.PlayerAdded:Connect(setup)
for _, p in Players:GetPlayers() do
	task.spawn(setup, p)
end

Players.PlayerRemoving:Connect(save)

game:BindToClose(function()
	for _, p in Players:GetPlayers() do
		task.spawn(save, p)
	end
	task.wait(3)
end)
