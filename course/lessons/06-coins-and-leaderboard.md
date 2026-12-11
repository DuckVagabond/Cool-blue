# Lesson 6: Coins and a saving leaderboard

**Goal:** Collectible coins, a leaderboard on screen, and progress that saves between visits.
**Time:** 40 minutes

## 1. Publish your game first
Saving needs a published place. **File > Publish**, fill in a name, genre and description, then click **Save**. Leave it unreleased for now (only you can open it).

## 2. Allow saving in Studio
**File > Experience Settings > Security**, turn on **Enable Studio Access to API Services**, and click **Save**. Without this, saves fail while testing in Studio.

## 3. Add the leaderboard + saving script
1. In Explorer, hover over **ServerScriptService**, click **+**, add a **Script**.
2. Paste the contents of `kit/luau/leaderstats_datastore.server.lua`.

What it does:
- Creates a folder called `leaderstats` for each player. Roblox shows its values in the top-right leaderboard automatically.
- Inside, an **IntValue** named `Coins`.
- On join, it loads the saved number. On leave (and on server shutdown), it saves.
- Saving is wrapped in `pcall` so a Roblox hiccup can't crash your script.

## 4. Make a coin
1. Insert a Part (a Cylinder rotated flat looks like a coin). Set it **Anchored**, **Color** gold, **Material** Neon.
2. Rename it `Coin`.
3. Add a **Script** inside it and paste `kit/luau/coin_pickup.server.lua`.

What it does: when a player touches the coin, it checks they have `leaderstats.Coins`, adds 1, hides the coin, waits 5 seconds, then brings it back.

## 5. Place lots of coins
Ctrl+D the coin and scatter them across stages, with the best ones in risky spots (near kill bricks!).

## 6. Test saving
1. Press **Play**, collect a few coins, note your total.
2. Press **Stop**, then **Play** again. Your coins should still be there.
3. If not, open **Output** and read the red/yellow warning.

## 7. Challenge (use AI)
- Ask: *"Make golden coins worth 5 and silver worth 1 using an Attribute on the part."*
- Ask: *"Add a sound and particle burst when a coin is collected."* (Prompt #26.)
- Ask: *"Give a bonus of 25 coins when someone touches Finish for the first time."*

## Checkpoint ✅
- [ ] A Coins stat appears on the leaderboard
- [ ] Touching coins increases it
- [ ] Coins survive stopping and restarting Play

## Stuck?
- *"Studio access to API Services" error in Output:* publish the game, then turn it on in File > Experience Settings > Security.
- *Coins don't increase:* the script must be a **Script** inside the coin, and the leaderstats script must be in ServerScriptService.
- *Saves sometimes fail:* Roblox limits how often you can save. The script saves on leave, which is safe. Don't save inside fast loops.
- *Data seems stuck at an old value:* change `"PlayerData_v1"` to `"PlayerData_v2"` to start fresh while testing.

## What's next
Lesson 7: a coin counter and welcome screen. Then debugging, playtesting, publishing and next steps (Lessons 8–11).
