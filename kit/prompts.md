# Brickprompt Prompt Library (starter set)

Paste into any AI assistant. Replace [BRACKETS]. Always tell the AI: **"Use Luau (Roblox), not plain Lua. Say which script type (Script/LocalScript/ModuleScript) and where in the Explorer it goes."**

## Setup / planning
1. "I'm a beginner making a Roblox [GENRE] game. Give me a 1-weekend plan with a checklist of small steps, each testable in Studio."
2. "List the 5 simplest mechanics that make a [GENRE] game fun, ordered from easiest to hardest to script."
3. "Explain the Roblox Explorer, Workspace, ServerScriptService, StarterPlayerScripts and ReplicatedStorage in simple words, with when to use each."

## Scripting
4. "Write a Luau Script that [BEHAVIOR]. Tell me exactly where to put it, and explain each line in one short comment."
5. "Write a leaderstats script with [STAT NAMES] that saves with DataStoreService using pcall and BindToClose."
6. "Make a part that gives the player [REWARD] when touched, with a debounce and a respawn timer."
7. "Create a RemoteEvent setup where a button click on the client asks the server to [ACTION]. The server must validate the request."
8. "Write a ModuleScript that holds my game's settings (prices, cooldowns, rewards) so I only edit numbers in one place."
9. "Add a checkpoint system for an obby: touching a checkpoint sets the player's respawn point."
10. "Write a timer/round system: intermission of [N] seconds, then a round of [M] seconds, announced to all players."

## UI
11. "Describe the exact Instances (ScreenGui, Frame, TextButton...) and properties to build a [UI NAME], then give the LocalScript that powers it."
12. "Make my UI scale on phones and PC using UDim2 scale and UIAspectRatioConstraint. List what to change."

## Debugging (paste the error from the Output window)
13. "Here's my script and the Output error. Explain the cause in plain English, then give the fixed script: [PASTE]"
14. "My script runs but [WHAT'S WRONG]. List the 5 most likely causes in order, and how to test each with print()."
15. "Review this script for exploits: can a player cheat by firing my RemoteEvents? Show fixes. [PASTE]"

## Building / design
16. "Give me a layout for an obby with [N] stages that gets harder gradually. Describe each stage in 2 sentences."
17. "Suggest a color palette and lighting settings (Atmosphere, ColorCorrection) for a [MOOD] map."

## Launch
18. "Write a Roblox game title, a description under 1000 characters, and 5 tags for my [GENRE] game. Honest, not clickbait."
19. "Give me a playtest checklist for mobile, console and PC, plus 10 questions to ask friends testing my game."
20. "Suggest a fair monetization plan using game passes and developer products that doesn't feel pay-to-win."


## More scripting
21. "Write a Luau script for a shop: a part with a ProximityPrompt that spends [N] Coins to give the player [ITEM/TOOL]. Check the player has enough coins on the server."
22. "Make a double-jump / sprint feature. Say which parts are LocalScript and which are Script, and explain why."
23. "Write a script that spawns [ENEMY/OBSTACLE] every [N] seconds in a random spot inside a defined area and cleans it up after [M] seconds."
24. "Create a simple NPC that walks between waypoints and resets players that touch it. Use PathfindingService or TweenService, whichever is simpler, and explain the choice."
25. "Write a daily reward system using DataStoreService that stores the last claim time and gives [REWARD] once every 24 hours. Use pcall."
26. "Add a sound effect and a short particle burst when a player collects a coin. Tell me which Instances to create and where."
27. "Write a Tool script for a [SWORD/GRAPPLE/SPEED COIL] with a cooldown of [N] seconds. Keep the logic on the server and validate it."
28. "Make moving platforms with TweenService that go between two positions forever, and carry the player without sliding off."

## More UI
29. "Build a main menu with a Play button that fades out, using TweenService. Give the Instance tree and the LocalScript."
30. "Create a shop UI with a scrolling list of items from a ModuleScript table. Each button fires a RemoteEvent. Show both the client and server scripts."
31. "Add a coin counter at the top of the screen that updates when leaderstats Coins changes, with a small pop animation."
32. "Show a toast notification (e.g. 'Checkpoint reached!') that slides in, waits 2 seconds, and slides out. Make it reusable as a ModuleScript."

## More debugging and safety
33. "Explain what 'attempt to index nil' means in Roblox with 3 beginner examples and how to fix each."
34. "Add print() statements to this script so I can see which lines run and in what order. Then tell me what to look for in the Output window: [PASTE]"
35. "My game lags. List the most common causes in Roblox (too many parts, loops without task.wait, unanchored parts, etc.) and how to check each in Studio."

## More design and launch
36. "Create a 10-minute onboarding for new players of my [GENRE] game: what they see, learn and do in order, with no big text walls."
37. "Write 5 short, honest patch-note posts for my game's updates, in a friendly tone for kids and teens."
38. "Give me a weekly plan to get my first 100 playtesters without spending money, with safe, rule-following places to share (no spam)."
39. "Write a short, kid-friendly game trailer script (30 seconds) with shot-by-shot descriptions I can record in Studio."
40. "Review my game idea [DESCRIBE]. What is the single most likely reason players quit in the first 2 minutes, and what 3 changes would fix it?"

> Tip: ask for one small feature at a time, test it, then continue. Big prompts produce big bugs.
> Security reminder: never trust the client. Anything involving coins, items or damage must be checked on the server.
