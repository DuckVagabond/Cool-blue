# Lesson 2: Build the obby

**Goal:** Build a 5-stage obstacle course (obby) with a start and a finish.
**Time:** 45 minutes

## 1. The core tools
On the **Home** tab:
- **Part** button: inserts a block. Click the arrow to pick Block, Sphere, Wedge, Cylinder.
- **Select / Move / Scale / Rotate**: change position, size and angle. (Shortcuts: Ctrl+1 to 4.)
- **Color / Material**: paint parts.

Turn on **Snap to Grid** (Model tab) so parts line up neatly.

## 2. The golden rule: Anchored
Select a part and look at **Properties > Anchored**. 
- **Anchored = on:** the part stays still in the air. 
- **Anchored = off:** it falls when the game starts.

**Anchor every obby platform.** This is the #1 beginner mistake.

## 3. Add a spawn
Insert a **SpawnLocation** (Model tab > Spawn). Move it to the start of your course. Players appear here.

## 4. Build five stages
Make each stage different and a little harder than the last. Easy ideas:

1. **Stairs:** a row of small parts rising in height.
2. **Gaps:** platforms with space between them. Start with small gaps and test by jumping; if you can't clear it easily, reduce the gap. 
3. **Narrow beam:** a long, thin part to walk across.
4. **Zig-zag:** platforms alternating left and right.
5. **Finale:** smaller platforms with larger gaps, leading to the finish.

**Tips**
- Press **Ctrl+D** to duplicate a part, then Move it.
- Use **Group** (Ctrl+G) to bundle a stage and give it a name like `Stage1`.
- Playtest after every stage, not just at the end.

## 5. The finish
Make a big, brightly colored platform at the end. Name it `Finish`. We'll add rewards later.

## 6. Name things
Rename parts and models in Explorer (click, press F2). `Stage3_Beam` beats `Part`. When you ask AI for help, clear names make its answers much better.

## Checkpoint ✅
- [ ] 5 stages, all Anchored
- [ ] A SpawnLocation at the start and a Finish at the end
- [ ] You can complete the course in Play mode without cheating

## Stuck?
- *Platforms vanish or fall:* they aren't Anchored.
- *You walk through something:* check **CanCollide** is on in Properties.
- *Too hard or too easy:* adjust gap sizes in small steps, then test again.
