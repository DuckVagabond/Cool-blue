# Lesson 7: UI basics — a coin counter and a welcome screen

**Goal:** Show the player's coins on screen and add a start screen with a Play button.
**Time:** 40 minutes

## 1. How Roblox UI works
- UI lives in **StarterGui**. Whatever is inside is copied to each player when they join.
- Everything sits inside a **ScreenGui** (the canvas).
- Inside it you add **Frames** (boxes), **TextLabels** (text) and **TextButtons** (clickable text).
- UI scripts are **LocalScripts**, because UI runs on the player's own device.

## 2. Build the coin counter
1. In Explorer, hover over **StarterGui**, click **+**, add a **ScreenGui**. Name it `HUD`.
2. Inside `HUD`, add a **TextLabel**. Name it `CoinLabel`.
3. In Properties set: 
   - **Position:** `{0.02, 0},{0.02, 0}` (top-left) 
   - **Size:** `{0.2, 0},{0.07, 0}` 
   - **Text:** `Coins: 0` 
   - **TextScaled:** on 
   - **BackgroundTransparency:** `0.3`
4. Inside `CoinLabel`, add a **LocalScript** and paste:

```lua
local Players = game:GetService("Players")

local player = Players.LocalPlayer
local label = script.Parent

-- wait for the server to create leaderstats (Lesson 6)
local coins = player:WaitForChild("leaderstats"):WaitForChild("Coins")

local function update()
	label.Text = "Coins: " .. coins.Value
end

update()
coins:GetPropertyChangedSignal("Value"):Connect(update)
```

Play the game and collect coins. The label should update.

**Why `Scale` not `Offset`?** The first number in each pair is Scale (a fraction of the screen). Using Scale makes your UI fit phones and PCs.

## 3. Build the welcome screen
1. Inside StarterGui add another **ScreenGui**. Name it `Welcome`. Turn **ResetOnSpawn** *off* so it doesn't come back every time you die.
2. Inside it add a **Frame** named `Panel`: **Size** `{1,0},{1,0}`, dark color.
3. Inside `Panel` add a **TextLabel** (the title, e.g. "My First Obby") and a **TextButton** named `PlayButton` with text `Play`.
4. Inside `Panel` add a **LocalScript**:

```lua
local TweenService = game:GetService("TweenService")

local panel = script.Parent
local button = panel:WaitForChild("PlayButton")

button.Activated:Connect(function()
	local goal = { Position = UDim2.new(0, 0, -1, 0) } -- slide up off screen
	local tween = TweenService:Create(panel, TweenInfo.new(0.6), goal)
	tween:Play()
	tween.Completed:Wait()
	panel.Visible = false
end)
```

**What it does:** when the button is clicked or tapped (`Activated` works on mouse, touch and gamepad), the panel slides up and then hides.

## 4. Make it look good (with AI)
Prompts to try:
- *"Add a UICorner and UIStroke to this frame and describe the properties to set."*
- *"Make the Play button grow slightly when the mouse hovers over it with TweenService."*
- Prompt #12 in the library: make UI scale on phones.

## 5. Check on a phone view
Use **Device Simulator**, a toolbar above the 3D viewport with buttons for Phone, Desktop, Console and Headset. It's in beta: if you don't see it, open **File > Beta Features**, enable **New Device Simulator**, and restart Studio. Pick a phone to see how your UI looks on a small screen. Text that's cut off or buttons that are too small need Scale-based sizes.

## Checkpoint ✅
- [ ] A coin counter that updates live
- [ ] A welcome panel that slides away when you press Play
- [ ] It still looks fine in phone view

## Stuck?
- *Label never changes:* the script must be a **LocalScript**, a child of the label, and the leaderstats script from Lesson 6 must be running.
- *"Infinite yield possible" in Output:* the `Coins` stat doesn't exist. Check the name and that Lesson 6's script is in ServerScriptService.
- *Welcome screen reappears after dying:* set ScreenGui **ResetOnSpawn** to off.
- *Button does nothing:* make sure it's a TextButton (not a TextLabel) and named exactly `PlayButton`.
