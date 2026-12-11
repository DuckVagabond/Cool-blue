# Lesson 3: Your AI co-pilot

**Goal:** Learn how to get working Luau code from an AI assistant, and where to put it.
**Time:** 30 minutes

## 1. Luau in one minute
Roblox scripts use **Luau**, a version of Lua. Always tell the AI: **"Use Luau for Roblox."**

## 2. Three script types
| Type | Runs on | Put it in | Use for |
|---|---|---|---|
| **Script** | The server | ServerScriptService, or inside a Part | Game rules, saving, rewards |
| **LocalScript** | One player's device | StarterPlayerScripts, StarterGui, or a Tool | UI, input, camera |
| **ModuleScript** | Whoever requires it | ReplicatedStorage or ServerStorage | Shared code and settings |

**Rule of thumb:** anything that matters (coins, items, damage) is decided by a **Script on the server**. Never trust the client.

## 3. A good prompt has 4 parts
1. **Context:** "I'm a beginner making a Roblox obby."
2. **Task:** "Write a script that [one small thing]."
3. **Location:** "Tell me the script type and where it goes in the Explorer."
4. **Style:** "Comment each section in simple words."

Example:
> I'm a beginner making a Roblox obby. Use Luau. Write a Script that makes a Part reset any player who touches it. Tell me the script type and where to put it, and add short comments.

## 4. Add a script to a part
1. In Explorer, hover over the Part and click the **+** button.
2. Choose **Script**.
3. Double-click it, delete the default `print("Hello world!")`, and paste the AI's code.

## 5. Read errors in the Output window
Play the game. If something breaks, the Output window shows a red message with a script name and **line number**. Copy the whole message and send it back with your script. Prompt #13 in the library does this.

## 6. Rules for working with AI
1. **One small feature at a time.** Test before asking for more.
2. **Check the location.** Many bugs come from the right code in the wrong place.
3. **Never paste passwords or personal info** into an AI chat.
4. **Don't trust blindly.** AI can invent function names. If Output says something doesn't exist, tell the AI and ask for a fix.
5. **Understand what you keep.** Ask "explain this line" until it makes sense. That's how you actually learn.

## Checkpoint ✅
- [ ] You can say which script type and where for a given job
- [ ] You wrote one prompt using the 4 parts
- [ ] You know where to find errors (Output) and how to send them back

## Practice
Ask your AI: *"Explain the Roblox Explorer, Workspace, ServerScriptService and ReplicatedStorage in simple words."* (Prompt #3.)
