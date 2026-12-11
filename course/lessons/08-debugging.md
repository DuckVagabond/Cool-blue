# Lesson 8: Debugging with AI

**Goal:** Find and fix bugs yourself, and use AI as a helper instead of a crutch.
**Time:** 35 minutes

## 1. Bugs are normal
Every developer's code breaks. The skill is finding *why*. Use this loop:

**Reproduce → Read the Output → Add prints → Fix one thing → Test again.**

## 2. Read the Output window
Open **View > Output**. Colors mean:
- **White:** normal `print()` messages
- **Yellow:** warnings
- **Red:** errors. These include the script name and **line number**. Double-click the line to jump there.

## 3. Common errors and what they mean
| Message | Usually means |
|---|---|
| `attempt to index nil with 'X'` | A variable is `nil` (missing) when you used `.X` on it. Something wasn't found, or ran too early. |
| `X is not a valid member of Y` | You misspelled a name, or that object isn't there. Names are case-sensitive. |
| `Infinite yield possible on ...:WaitForChild("X")` | The script is waiting for an object that never appears. |
| `attempt to call a nil value` | You called a function that doesn't exist. AI sometimes invents function names. |
| Nothing happens, no error | The script is in the wrong place, Disabled, or the event never fires. Use prints. |

## 4. Use print() to see what's happening
```lua
part.Touched:Connect(function(hit)
	print("Touched by:", hit.Name)
	local player = Players:GetPlayerFromCharacter(hit.Parent)
	print("Player found?", player)
	...
end)
```
If the first print never shows, the event isn't firing. If the second prints `nil`, the thing touching wasn't a player. Each print narrows the problem.

## 5. Breakpoints (pro tip)
Click in the gray margin left of a line number in the script editor. A red dot appears. In Play mode, the game **pauses** on that line, and you can inspect variable values in the **Watch** window (View tab). Press **Continue** to resume.

## 6. Test as multiple players
In the dropdown next to the Play button, choose **Server & Clients**, pick 1–2 clients, and press Play (or F7) to start a server with extra players. Many bugs (like saving, leaderboards and shared state) only show up with more than one player.

## 7. Exercise: fix this buggy script
Put in a Part. It should turn the part red when touched, but doesn't work:

```lua
local part = script.Parent

part.Touched:Connect(function(hit)
	if hit.Parent:FindFirstChild("Humanoid") then
		part.BrickColor = BrickColor.New("Really red")
		part.Transparancy = 0.5
	end
end)
```
Find the error from the Output window before looking at the answer. 

<details>
<summary>Answer</summary>
`Transparancy` is misspelled. It should be `Transparency`. Output shows: <code>Transparancy is not a valid member of Part</code>.
</details>

## 8. Using AI to debug well
Send the AI: **(1)** the full script, **(2)** the exact Output message, **(3)** what you expected, **(4)** what happened, **(5)** where the script lives. Prompts #13, #14 and #34 are made for this.

Then:
- Ask it to **explain** the cause before giving a fix.
- Apply **one** fix at a time.
- If the fix doesn't work, send the *new* error, not just "still broken".

## Checkpoint ✅
- [ ] You found the typo in the exercise from the Output message
- [ ] You used print() to trace one script
- [ ] You can write a debugging prompt with all five parts

## Stuck?
- *Output is empty:* turn it on in View, and check the filter at the top isn't hiding messages.
- *Too many messages:* click the Clear button, then reproduce the bug.
