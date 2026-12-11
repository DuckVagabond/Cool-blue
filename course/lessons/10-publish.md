# Lesson 10: Publish your game

**Goal:** Put your game on Roblox and let friends play it.
**Time:** 30 minutes

> Menu names in this lesson were checked against Roblox's official documentation (create.roblox.com/docs). Roblox changes its website and rules from time to time. If something has moved, search for the name in Studio or on create.roblox.com.

## 1. Final checks first
- [ ] No red errors in Output while playing
- [ ] You've finished Lesson 9's checklist
- [ ] Anything copied from the Toolbox has been checked for scripts you don't recognize

## 2. Publish for the first time
1. In Studio, go to **File > Publish**.
2. The **Game details** window opens. Fill in:
   - an **icon** and **thumbnail** (optional at first)
   - **Name**
   - **Genre** (and optional Subgenre)
   - **Description**: a short summary of what players can expect
3. Click **Save**.

Your game is now saved to your account in the cloud. **By default only you, and people with Edit access, can open it.** That is safe: nothing is public yet.

## 3. Write a good title and description
- **Title:** clear and searchable, e.g. "Rainbow Obby: 20 Stages". Don't spam repeated words or use lots of emojis.
- **Description:** put what the game is in the first sentence, then how to play. Be honest. Roblox requires that names, icons and descriptions accurately represent the game and follow its Community Standards.
- Prompt #18 in the library helps with this.

## 4. Invite early testers (best way to share with friends)
Before a full public release you can invite up to **10 early testers** who can play your game. Roblox limits which ages can be invited together, so check the rules in the Publish window or the docs page "Create and publish games and places".

This is the simplest way to get friends playing today, with no fees or extra steps.

## 5. Going public: read this part carefully
Releasing your game to everyone is controlled by Roblox's **release requirements**. They exist to keep players safe. They change over time, so always check the current page: create.roblox.com/docs/production/publishing/publish-games-and-places

As of this writing:

**Release to ages 16+ and Trusted Friends**
- Your account is in good standing and at least 2 days old.
- You complete an **age check** (facial age estimation or government ID).
- You answer the **Content Ratings Questionnaire** (see below).

**Release to all ages (including Roblox Kids)** needs everything above, plus:
- Account verification (facial age estimation if you're under 18).
- 2-step verification (2FA) on your Roblox account.
- One of: an active Roblox Plus or Premium subscription for 2 consecutive months, **or** a one-time, refundable publishing fee in Robux, **or** passing Roblox's evaluation for Kids accounts.
- A fully completed questionnaire with a rating suitable for younger players.

**If you are under 18, talk to a parent or guardian before you do any of this.** Age checks, subscriptions and Robux fees are decisions for a parent or guardian to make. Playing with early-tester friends is a great way to start with none of it.

## 6. The Content Ratings Questionnaire
When you release, Studio shows a **Content Ratings Questionnaire**, starting with whether your game contains age-restricted content.
- Answer honestly.
- A simple obby with no mature content is usually a "No". That gives a "Content May Vary" rating and releases to age-checked 16+ players.
- To reach younger players you complete the whole questionnaire in the Creator Hub.

## 7. Set your audience
In the **Creator Dashboard** (create.roblox.com), select your game and go to **Publish settings > Manage Audience**. There you choose who can play: early testers, playtesters, friends, or everyone (subject to the requirements above).

## 8. After publishing
- **Update your game:** edit in Studio, then use **File > Publish** again. Players get the new version when they next join.
- **Check results:** the Creator Dashboard shows visits and how long players stay.

## Checkpoint ✅
- [ ] Your game is published (saved to your account) with a name, genre and description
- [ ] You invited at least 2–3 early testers, or released it as far as the rules allow for you
- [ ] You've played it from Roblox itself (not only in Studio)

## Stuck?
- *Can't release publicly:* check the release requirements above. Most often it's the age check, 2FA or an account that is too new.
- *Friends can't join:* they must be invited as early testers, or the game must be released to a matching audience.
- *Coins don't save in the published game:* check your DataStore script is in ServerScriptService, and open the in-game Developer Console (F9) on the live server to look for red errors.
