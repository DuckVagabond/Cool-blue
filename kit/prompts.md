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

> Tip: ask for one small feature at a time, test it, then continue. Big prompts produce big bugs.
> (Expand this file to 40+ before launch — see launch/plan.md.)
