# Ad copy and posts

Replace [LINK] with your product or free-sample page. Keep claims true: it's a beginner starter kit, not a promise of a hit game or income. Not affiliated with Roblox.

## Short video script (30–45 s, TikTok / Shorts / Reels)
**Hook (0–3s):** "I built a coin system for a Roblox game in 60 seconds with AI."
**Show (3–30s):** Screen recording: type the prompt → paste script into Studio → press Play → collect a coin → leaderboard goes up.
**Close (30–40s):** "I put these prompts, scripts and a beginner course in one kit. Pay once, no subscription. Link in bio."
**On-screen text:** "Roblox + AI starter kit · $29 once"

Alternative hooks:
- "Your kid wants to make a Roblox game. Here's how to start this weekend."
- "Stop paying monthly for Roblox courses."
- "Day 1 of making an obby with AI. It actually worked."

## Ads (Meta / TikTok)

### Version A: parents
**Headline:** Help your kid build a real Roblox game
**Primary text:** Screen time that teaches something. Brickprompt is a step-by-step starter kit: AI prompts, working scripts and a beginner course. Your child builds an obby with a saving leaderboard, from scratch. One payment of $29, no subscription.
**CTA:** Learn more

### Version B: teen creators (13+; target parents or follow platform rules for minors)
**Headline:** Make your first Roblox game with AI
**Primary text:** No coding experience? No problem. Copy-paste prompts, tested scripts and lessons that take you from empty baseplate to published game. Pay once, keep it forever.
**CTA:** Get the kit

### Version C: teachers / clubs
**Headline:** A ready-made Roblox project for your STEM club
**Primary text:** Six lessons, checklists and scripts that work out of the box. Students build an obby, learn real scripting basics and use AI responsibly. One-time purchase.
**CTA:** See what's inside

## Community posts (follow each place's rules; lead with value, no spam)

### Reddit / DevForum style: free value first
**Title:** I wrote a beginner-friendly coin + saving leaderboard script (free)
**Body:**
Sharing a clean leaderstats + DataStore script that saves coins using pcall and BindToClose, plus a coin pickup that respawns. Free to use. [paste the code]

Happy to answer questions. If you want the full beginner kit (prompts + a lesson series), there's a link in my profile. No pressure.

### Facebook parent/teacher groups (ask admins first)
Hi all, I put together a beginner starter kit for kids who want to make their own Roblox game using AI to help them learn scripting: prompts, working scripts and a step-by-step course. One-time $29, no subscription, 7-day refund if it doesn't work for you. Happy to share a free sample first if you'd like to try it. [LINK]

## Personal message (best for sale #1)
Hey [Name]! I just finished a beginner Roblox + AI starter kit (prompts, scripts, and a step-by-step course to build a first game). Launch price is $19 for the first 20 buyers. Want me to send you a free sample first, or the link?

## Hashtags
#roblox #robloxdev #robloxstudio #luau #gamedev #aitools #learntocode #parenting

---

# Free-sample email (the lead magnet)

Use this as the confirmation email after someone signs up for the free sample (use Mailchimp, MailerLite, Beehiiv, or Gumroad's free product). 

**Subject:** Your free Roblox + AI starter pack 🎮
**Preview text:** 5 prompts + a working script, ready to paste into Studio

Hi [First name],

Thanks for grabbing the free starter pack. Here's what's inside:

1. **5 beginner prompts** to get working Luau code from your AI assistant
2. **The kill brick script**: paste it into a part and it resets any player who touches it
3. **A 3-minute guide** to adding it in Roblox Studio

**Try it now (10 minutes):**
1. Open Roblox Studio and make a new Baseplate.
2. Insert a Part, set Anchored on, name it KillBrick.
3. Hover over it, click +, add a Script, paste the code below, and press Play.

```lua
local part = script.Parent

part.Touched:Connect(function(hit)
	local humanoid = hit.Parent and hit.Parent:FindFirstChildOfClass("Humanoid")
	if humanoid and humanoid.Health > 0 then
		humanoid.Health = 0
	end
end)
```

If it works, you just wrote your first Roblox script. If it doesn't, reply to this email and tell me what you see. I read every reply.

Want the rest? The full **Brickprompt Starter Kit** has 40 prompts, more tested scripts (coins, saving leaderboard, checkpoints) and a step-by-step course. One payment of $29, no subscription, 7-day refund if you get stuck and I can't help.

👉 [LINK]

Happy building,
[Your name]

P.S. Reply with the kind of game you want to make. I'll send you a prompt for it.

*Brickprompt is independent and not affiliated with Roblox Corporation.*

---

## Follow-up emails (optional, send automatically)

**Day 2 · Subject:** Did your script work?
Hi [First name], quick check: did the kill brick work for you? If you got stuck, reply with what you see in the Output window and I'll help. Here's a tip: if nothing happens, the script is usually in the wrong place or the part isn't a child of the script. [LINK]

**Day 4 · Subject:** Build a coin system in 20 minutes
Short walkthrough of adding coins and a leaderboard that saves. The full steps, with every script, are Lesson 6 in the kit. [LINK]

**Day 7 · Subject:** Launch price ends tonight
The $19 launch price for the first 20 buyers ends [date/time]. After that it's $29. No subscription either way. [LINK]
