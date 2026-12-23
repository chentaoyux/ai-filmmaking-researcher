# How I Built a Roblox Dungeon Crawler With Claude and Higgsfield

https://higgsfield.ai/@thedevking/blogs/how-i-built-a-roblox-dungeon-crawler-with-claude-and-higgsfield

Use promo code HIGGSGIFT_75 for up to 75% off an eligible Higgsfield plan. Apply promo code and check your discount at checkout.

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>

The first time I tried to start a run at my glowing portal, absolutely nothing happened. I’d built a whole dungeon behind it. I just couldn’t get in.

By the end of the video I was three rooms deep, staring up at a Magma Titan with 3,000 HP. If you’re following along, your first goal is much smaller. Get one room working, clear it and watch the gate open.

I’m Tap from TheDevKing. Higgsfield sponsored this tutorial. I used Claude Code to build and script the game in Roblox Studio, Higgsfield for the art and 3D models, and Blender to clean up the models and animate them.



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F201e33a1-d96a-4da3-b9c7-5aaeab4b8f92.jpg&w=1280&q=85>)

That’s the boss I was trying to get to. Notice how much of the screen his health bar takes up.

## 1. Make sure Claude can actually change your game

Open a new experience in Roblox Studio. In the Assistant panel, open the three dots, go to Settings → MCP Servers and copy the setup instructions for Claude Code.

In the Claude desktop app, click Code, choose a folder for this game and paste those instructions. Start a fresh session in that folder. Studio should show a connected client. Here’s my first test.

~~~text
Check whether you can see my open Roblox Studio place. Tell me the place name and whether I’m in Edit or Play mode. If it’s my new test place in Edit mode, create one anchored part named ConnectionTest in front of my camera. Tell me where to look. Don’t change anything else.
~~~

<https://claude.ai/new?q=Check%20whether%20you%20can%20see%20my%20open%20Roblox%20Studio%20place.%20Tell%20me%20the%20place%20name%20and%20whether%20I%E2%80%99m%20in%20Edit%20or%20Play%20mode.%20If%20it%E2%80%99s%20my%20new%20test%20place%20in%20Edit%20mode%2C%20create%20one%20anchored%20part%20named%20ConnectionTest%20in%20front%20of%20my%20camera.%20Tell%20me%20where%20to%20look.%20Don%E2%80%99t%20change%20anything%20else.&model=claude-fable-5-2>

Look for the part in Studio. Once you see it, remove the test part and save the new experience. I called mine “My First Game.”

Now open Higgsfield’s MCP page, choose Claude Code, copy the setup message into that same project and complete the browser sign-in. In the video this sets up the Higgsfield CLI. Studio gives Claude access to the place. Higgsfield gives it the tools to create the assets.

<https://higgsfield.ai/mcp>

CONNECT HIGGSFIELD MCP IN CLAUDE

Then recreate the workflow

Connect MCP

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/be2c4.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/54ec6.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/39792.svg>)

[IMG](<https://static.higgsfield.ai/mcp/blog-connect-20261110/07bf8.svg>)

Use Copy prompt below and paste each one into the Code tab with your game folder open. If you start a fresh session, choose the same folder. Check the cost before approving a generation.

## 2. Make two files before you build anything

I put the whole game idea into one message. The important part was what I asked for at the end. I wanted a plan I could read and a short set of instructions Claude would see the next time I opened the project.

~~~text
Plan an original Roblox dungeon crawler. Start in a rustic green medieval lobby with a spawn circle, a portal, a blacksmith, an inventory and a physical leaderboard. The first dungeon is a volcano. Plan three rooms of magma golems, each with a lava gate that opens when the room is clear, then a separate boss arena.

The Magma Titan rises from a lava lake. The camera shakes, it roars, and its name and health bar appear. Give it a ground slam with a red warning circle, a rock throw and a golem summon at half health. For the player, use click for a basic attack, Q for a spin and E for a dash.

Start at level 1, cap the first version at 10 and unlock Hard at 5. Plan XP, coins, loot, three gear rarities and blacksmith upgrades. Include a dark medieval HUD, sound cues, music and a return to the lobby after a run.

Write gameplan.md with the map, rules, asset list, build order and a test for each stage. Write a short CLAUDE.md telling future sessions to read that plan, record decisions, keep game progress on the server and ask before paid generations or publishing. Flag open decisions, including solo versus group play. Stop before building anything.
~~~

<https://claude.ai/new?q=Plan%20an%20original%20Roblox%20dungeon%20crawler.%20Start%20in%20a%20rustic%20green%20medieval%20lobby%20with%20a%20spawn%20circle%2C%20a%20portal%2C%20a%20blacksmith%2C%20an%20inventory%20and%20a%20physical%20leaderboard.%20The%20first%20dungeon%20is%20a%20volcano.%20Plan%20three%20rooms%20of%20magma%20golems%2C%20each%20with%20a%20lava%20gate%20that%20opens%20when%20the%20room%20is%20clear%2C%20then%20a%20separate%20boss%20arena.%0A%0AThe%20Magma%20Titan%20rises%20from%20a%20lava%20lake.%20The%20camera%20shakes%2C%20it%20roars%2C%20and%20its%20name%20and%20health%20bar%20appear.%20Give%20it%20a%20ground%20slam%20with%20a%20red%20warning%20circle%2C%20a%20rock%20throw%20and%20a%20golem%20summon%20at%20half%20health.%20For%20the%20player%2C%20use%20click%20for%20a%20basic%20attack%2C%20Q%20for%20a%20spin%20and%20E%20for%20a%20dash.%0A%0AStart%20at%20level%201%2C%20cap%20the%20first%20version%20at%2010%20and%20unlock%20Hard%20at%205.%20Plan%20XP%2C%20coins%2C%20loot%2C%20three%20gear%20rarities%20and%20blacksmith%20upgrades.%20Include%20a%20dark%20medieval%20HUD%2C%20sound%20cues%2C%20music%20and%20a%20return%20to%20the%20lobby%20after%20a%20run.%0A%0AWrite%20gameplan.md%20with%20the%20map%2C%20rules%2C%20asset%20list%2C%20build%20order%20and%20a%20test%20for%20each%20stage.%20Write%20a%20short%20CLAUDE.md%20telling%20future%20sessions%20to%20read%20that%20plan%2C%20record%20decisions%2C%20keep%20game%20progress%20on%20the%20server%20and%20ask%20before%20paid%20generations%20or%20publishing.%20Flag%20open%20decisions%2C%20including%20solo%20versus%20group%20play.%20Stop%20before%20building%20anything.&model=claude-fable-5-2>

Check that both files exist. The prompts below are cleaned up for you to reuse. Swap the theme if you want, but keep the build order.

## 3. Pick the look of the dungeon

I wanted a peaceful place to come back to, so I kept the lava in the dungeon. Getting the look right here saved me from having to explain the same thing for every wall, enemy and menu.

~~~text
Read gameplan.md. Use Higgsfield to plan four concept images in one stylized, low-poly fantasy style. Show the total cost and wait for my approval. I want a wide boss arena with a lava lake, a playable golem room with pillars and a glowing gate, a hero shot of the Magma Titan rising from the lake, and a clean front, side, back and three-quarter character sheet of that same Titan. Compare the head and silhouette across the last two images before we model it.
~~~

<https://claude.ai/new?q=Read%20gameplan.md.%20Use%20Higgsfield%20to%20plan%20four%20concept%20images%20in%20one%20stylized%2C%20low-poly%20fantasy%20style.%20Show%20the%20total%20cost%20and%20wait%20for%20my%20approval.%20I%20want%20a%20wide%20boss%20arena%20with%20a%20lava%20lake%2C%20a%20playable%20golem%20room%20with%20pillars%20and%20a%20glowing%20gate%2C%20a%20hero%20shot%20of%20the%20Magma%20Titan%20rising%20from%20the%20lake%2C%20and%20a%20clean%20front%2C%20side%2C%20back%20and%20three-quarter%20character%20sheet%20of%20that%20same%20Titan.%20Compare%20the%20head%20and%20silhouette%20across%20the%20last%20two%20images%20before%20we%20model%20it.&model=claude-fable-5-2>

~~~text
Use the approved concepts as references. Quote two map images in Higgsfield and wait for approval. Show the same layout from above and at an angle. Put the green lobby on a separate island. Make the route through three lava rooms and the final arena easy to follow. Show the results side by side before building anything.
~~~

<https://claude.ai/new?q=Use%20the%20approved%20concepts%20as%20references.%20Quote%20two%20map%20images%20in%20Higgsfield%20and%20wait%20for%20approval.%20Show%20the%20same%20layout%20from%20above%20and%20at%20an%20angle.%20Put%20the%20green%20lobby%20on%20a%20separate%20island.%20Make%20the%20route%20through%20three%20lava%20rooms%20and%20the%20final%20arena%20easy%20to%20follow.%20Show%20the%20results%20side%20by%20side%20before%20building%20anything.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F1479f25d-8e23-4d5e-94f6-f7484e3072d8.jpg&w=1280&q=85>)

I picked the angled map. I could see the route, but the portal was in the wrong spot.

~~~text
I like the angled layout best. Move the portal down to the steps and label every room. Keep the rest of the layout the same. Quote any image edit first, wait for approval and save the result as a new version.
~~~

<https://claude.ai/new?q=I%20like%20the%20angled%20layout%20best.%20Move%20the%20portal%20down%20to%20the%20steps%20and%20label%20every%20room.%20Keep%20the%20rest%20of%20the%20layout%20the%20same.%20Quote%20any%20image%20edit%20first%2C%20wait%20for%20approval%20and%20save%20the%20result%20as%20a%20new%20version.&model=claude-fable-5-2>

## 4. Walk through a gray room first

My first room was way out in the distance and the doorway was off-center. You can find both problems in a few seconds by spawning in.

~~~text
Read the plan and inspect the approved map. Block out Room 1 near the origin in Roblox Studio using simple gray parts. Add a temporary test spawn and center the exit in the far wall. Keep a clear path through the room. Let me walk it before you decorate. Make a list of reusable pieces we’ll need from the reference and save it as room1_kit_list.md. Don’t generate assets yet.
~~~

<https://claude.ai/new?q=Read%20the%20plan%20and%20inspect%20the%20approved%20map.%20Block%20out%20Room%201%20near%20the%20origin%20in%20Roblox%20Studio%20using%20simple%20gray%20parts.%20Add%20a%20temporary%20test%20spawn%20and%20center%20the%20exit%20in%20the%20far%20wall.%20Keep%20a%20clear%20path%20through%20the%20room.%20Let%20me%20walk%20it%20before%20you%20decorate.%20Make%20a%20list%20of%20reusable%20pieces%20we%E2%80%99ll%20need%20from%20the%20reference%20and%20save%20it%20as%20room1_kit_list.md.%20Don%E2%80%99t%20generate%20assets%20yet.&model=claude-fable-5-2>

My first kit had 13 pieces. That’s enough for one bad decision to get expensive. Try a single pillar before you approve the rest.

~~~text
Review room1_kit_list.md with me. For each approved piece, plan one isolated Higgsfield reference image and then a 3D model. Start with a rock pillar. Show the available costs and flag any unknown costs before each paid step. After I approve the test, show me a contact sheet for the rest. Keep the arch separate from the glowing gate and keep the torches separate from the walls. Don’t convert rejected images.
~~~

<https://claude.ai/new?q=Review%20room1_kit_list.md%20with%20me.%20For%20each%20approved%20piece%2C%20plan%20one%20isolated%20Higgsfield%20reference%20image%20and%20then%20a%203D%20model.%20Start%20with%20a%20rock%20pillar.%20Show%20the%20available%20costs%20and%20flag%20any%20unknown%20costs%20before%20each%20paid%20step.%20After%20I%20approve%20the%20test%2C%20show%20me%20a%20contact%20sheet%20for%20the%20rest.%20Keep%20the%20arch%20separate%20from%20the%20glowing%20gate%20and%20keep%20the%20torches%20separate%20from%20the%20walls.%20Don%E2%80%99t%20convert%20rejected%20images.&model=claude-fable-5-2>

~~~text
For the remaining approved references, quote the 3D conversions and wait for approval. Use the approved models to build Room 1 around the gray layout. Test one import in Studio first. Keep the original files. Check the doorway against the center of the wall, close visible gaps and snap floating torches onto their mounts. Show me the room from player height. Once I approve it, reuse the kit for the other rooms and the arena. Build the green lobby separately.
~~~

<https://claude.ai/new?q=For%20the%20remaining%20approved%20references%2C%20quote%20the%203D%20conversions%20and%20wait%20for%20approval.%20Use%20the%20approved%20models%20to%20build%20Room%201%20around%20the%20gray%20layout.%20Test%20one%20import%20in%20Studio%20first.%20Keep%20the%20original%20files.%20Check%20the%20doorway%20against%20the%20center%20of%20the%20wall%2C%20close%20visible%20gaps%20and%20snap%20floating%20torches%20onto%20their%20mounts.%20Show%20me%20the%20room%20from%20player%20height.%20Once%20I%20approve%20it%2C%20reuse%20the%20kit%20for%20the%20other%20rooms%20and%20the%20arena.%20Build%20the%20green%20lobby%20separately.&model=claude-fable-5-2>



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KHTWvPzKqgCP5cv7p2j3GMliIG/55a441e8-d0e5-4453-834e-3346289cad2d.jpg>)

[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3KHTWvPzKqgCP5cv7p2j3GMliIG/6b9f1ffa-e59a-48d6-a7da-cc406e16e2a5.jpg>)

Left, the room I walked through to check the scale. Right, the first pass with the lava kit. You can still see spare pieces outside the walls.

If Claude says it made the models but Studio is empty, check Assistant → Settings → MCP Permissions. I had to add the folder containing the exported models. Point Studio to your project’s export folder and retry one import before generating anything again.

## 5. Try the gear on a dummy

The first armor looked great in the pictures. Then I put it on my avatar and basically none of it fit.

~~~text
Read gameplan.md and list the characters and gear we still need. Exclude the scenery we already made. Make a proposal for the golem, Titan and blacksmith, then organize the gear by common, rare and legendary. Start with one Higgsfield comparison sheet of the three helmets. Use gray iron, blue and silver, then gold and orange. Show the price before generating. Wait for me to pick the look before making the other gear or 3D models.
~~~

<https://claude.ai/new?q=Read%20gameplan.md%20and%20list%20the%20characters%20and%20gear%20we%20still%20need.%20Exclude%20the%20scenery%20we%20already%20made.%20Make%20a%20proposal%20for%20the%20golem%2C%20Titan%20and%20blacksmith%2C%20then%20organize%20the%20gear%20by%20common%2C%20rare%20and%20legendary.%20Start%20with%20one%20Higgsfield%20comparison%20sheet%20of%20the%20three%20helmets.%20Use%20gray%20iron%2C%20blue%20and%20silver%2C%20then%20gold%20and%20orange.%20Show%20the%20price%20before%20generating.%20Wait%20for%20me%20to%20pick%20the%20look%20before%20making%20the%20other%20gear%20or%203D%20models.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F33592226-448a-4f2f-85c6-7c9568529050.jpg&w=1280&q=85>)

Cover the labels. Can you still tell which one is legendary?

~~~text
Use the approved gear art. Show me the cost and ask before converting a single set to 3D with Higgsfield. Use Blender in the background to clean up the meshes, then fit that set to an actual Roblox dummy in Studio. Show the front and side while idle and walking. If the armor floats or clips, fit each piece to the matching body part and test again. Wait until I approve the fit before processing the other sets.
~~~

<https://claude.ai/new?q=Use%20the%20approved%20gear%20art.%20Show%20me%20the%20cost%20and%20ask%20before%20converting%20a%20single%20set%20to%203D%20with%20Higgsfield.%20Use%20Blender%20in%20the%20background%20to%20clean%20up%20the%20meshes%2C%20then%20fit%20that%20set%20to%20an%20actual%20Roblox%20dummy%20in%20Studio.%20Show%20the%20front%20and%20side%20while%20idle%20and%20walking.%20If%20the%20armor%20floats%20or%20clips%2C%20fit%20each%20piece%20to%20the%20matching%20body%20part%20and%20test%20again.%20Wait%20until%20I%20approve%20the%20fit%20before%20processing%20the%20other%20sets.&model=claude-fable-5-2>

I also picked a different design for the regular golem. The first one looked so much like the Titan that I was giving away my boss fight in Room 1.

## 6. Design one health bar before you make every menu

I asked for three different looks. C was the closest, so I asked for more versions of C. Then I shortened the nameplate and had Claude match the angles on the health and XP bars.

~~~text
Use Higgsfield to mock up three versions of just the player HUD over my lobby screenshot. Quote the cost first and wait. Include an avatar portrait, name, level, HP, XP and coins. Try A with dark panels and gold trim, B with wood and iron, and C with angled bars and fine gold details. Keep the middle of the screen clear and show me all three at gameplay size.
~~~

<https://claude.ai/new?q=Use%20Higgsfield%20to%20mock%20up%20three%20versions%20of%20just%20the%20player%20HUD%20over%20my%20lobby%20screenshot.%20Quote%20the%20cost%20first%20and%20wait.%20Include%20an%20avatar%20portrait%2C%20name%2C%20level%2C%20HP%2C%20XP%20and%20coins.%20Try%20A%20with%20dark%20panels%20and%20gold%20trim%2C%20B%20with%20wood%20and%20iron%2C%20and%20C%20with%20angled%20bars%20and%20fine%20gold%20details.%20Keep%20the%20middle%20of%20the%20screen%20clear%20and%20show%20me%20all%20three%20at%20gameplay%20size.&model=claude-fable-5-2>

~~~text
Use my chosen HUD as the reference. End the nameplate just after the player name. Give the health and XP bars matching angled right edges and square left edges. Show me what half health looks like. Once approved, build it with actual Roblox UI elements. Carry the style through to the inventory, ability icons, loot pop-up and boss bar. Keep the values editable and show the result in Play mode.
~~~

<https://claude.ai/new?q=Use%20my%20chosen%20HUD%20as%20the%20reference.%20End%20the%20nameplate%20just%20after%20the%20player%20name.%20Give%20the%20health%20and%20XP%20bars%20matching%20angled%20right%20edges%20and%20square%20left%20edges.%20Show%20me%20what%20half%20health%20looks%20like.%20Once%20approved%2C%20build%20it%20with%20actual%20Roblox%20UI%20elements.%20Carry%20the%20style%20through%20to%20the%20inventory%2C%20ability%20icons%2C%20loot%20pop-up%20and%20boss%20bar.%20Keep%20the%20values%20editable%20and%20show%20the%20result%20in%20Play%20mode.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F29b11e5b-6941-497d-aeac-2019fe01ff49.jpg&w=1280&q=85>)

I checked the HUD against the bright lobby. The health bar, coins and abilities all have to read while you’re moving.

## 7. Animate one move, then connect the game

I used Blender in the background for the animations. I started with just one, because if the first one looks off, I don’t want fourteen more like it.

~~~text
Read gameplan.md and list the animations for the player, golem and Titan. Start with the player’s basic attack animation only. Use the existing R15 rig and headless Blender with inverse kinematics. Preview the motion on a dummy in Studio, check that the feet stay grounded and show me the timing. Wait for feedback before doing the spin, dash and enemy animations.
~~~

<https://claude.ai/new?q=Read%20gameplan.md%20and%20list%20the%20animations%20for%20the%20player%2C%20golem%20and%20Titan.%20Start%20with%20the%20player%E2%80%99s%20basic%20attack%20animation%20only.%20Use%20the%20existing%20R15%20rig%20and%20headless%20Blender%20with%20inverse%20kinematics.%20Preview%20the%20motion%20on%20a%20dummy%20in%20Studio%2C%20check%20that%20the%20feet%20stay%20grounded%20and%20show%20me%20the%20timing.%20Wait%20for%20feedback%20before%20doing%20the%20spin%2C%20dash%20and%20enemy%20animations.&model=claude-fable-5-2>

Before asking Claude to connect everything, I gave it a chance to ask me questions. I went with the whole server entering together, PC controls first, and placeholders for sound and visual effects.

~~~text
Read gameplan.md and CLAUDE.md. Inspect what’s actually in Studio. Ask me any unresolved questions before scripting. Build one playable route from lobby to portal to Room 1, then back to the lobby with loot. Track room state, enemy count and rewards on the server. Connect the UI to real values. Make it work with one player and test that clearing the room opens the gate exactly once. Stop and show me that run before extending it to the other rooms, Titan, inventory, upgrades and leaderboard.
~~~

<https://claude.ai/new?q=Read%20gameplan.md%20and%20CLAUDE.md.%20Inspect%20what%E2%80%99s%20actually%20in%20Studio.%20Ask%20me%20any%20unresolved%20questions%20before%20scripting.%20Build%20one%20playable%20route%20from%20lobby%20to%20portal%20to%20Room%201%2C%20then%20back%20to%20the%20lobby%20with%20loot.%20Track%20room%20state%2C%20enemy%20count%20and%20rewards%20on%20the%20server.%20Connect%20the%20UI%20to%20real%20values.%20Make%20it%20work%20with%20one%20player%20and%20test%20that%20clearing%20the%20room%20opens%20the%20gate%20exactly%20once.%20Stop%20and%20show%20me%20that%20run%20before%20extending%20it%20to%20the%20other%20rooms%2C%20Titan%2C%20inventory%2C%20upgrades%20and%20leaderboard.&model=claude-fable-5-2>

Then came the portal problem. If you get stuck, give Claude a screenshot and tell it exactly where the game stopped doing what you expected.

~~~text
In Play mode I walk up to the lobby portal, but I can’t start a dungeon. Use the screenshot and Studio Output to trace what happens from the interaction to the room transition. Identify the first step that fails. Make the smallest fix you can, then test starting a run, returning to the lobby and starting a second run. Tell me what changed and what you verified.
~~~

<https://claude.ai/new?q=In%20Play%20mode%20I%20walk%20up%20to%20the%20lobby%20portal%2C%20but%20I%20can%E2%80%99t%20start%20a%20dungeon.%20Use%20the%20screenshot%20and%20Studio%20Output%20to%20trace%20what%20happens%20from%20the%20interaction%20to%20the%20room%20transition.%20Identify%20the%20first%20step%20that%20fails.%20Make%20the%20smallest%20fix%20you%20can%2C%20then%20test%20starting%20a%20run%2C%20returning%20to%20the%20lobby%20and%20starting%20a%20second%20run.%20Tell%20me%20what%20changed%20and%20what%20you%20verified.&model=claude-fable-5-2>



[IMG](<https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd2ol7oe51mr4n9.cloudfront.net%2Fuser_3KHTWvPzKqgCP5cv7p2j3GMliIG%2F59f071b1-f120-4fe3-a94c-8fcfd00d425e.jpg&w=1280&q=85>)

When the last golem went down, the lava gate opened and I got a common Iron Chestplate.

Once the gate works, give Claude the go-ahead to build out the run.

~~~text
Extend the working room using our approved map. Start the group together, count surviving enemies in each of the three rooms and open only the next gate when the last golem goes down. Trigger the Titan cutscene once when we enter the arena. Give the Titan 3,000 HP as a first test and record how long the encounter lasts at normal player stats. Award loot once, return us to the lobby and let us equip a drop or upgrade at the blacksmith. Confirm inventory, XP and coins survive rejoining. Leave publishing to me.
~~~

<https://claude.ai/new?q=Extend%20the%20working%20room%20using%20our%20approved%20map.%20Start%20the%20group%20together%2C%20count%20surviving%20enemies%20in%20each%20of%20the%20three%20rooms%20and%20open%20only%20the%20next%20gate%20when%20the%20last%20golem%20goes%20down.%20Trigger%20the%20Titan%20cutscene%20once%20when%20we%20enter%20the%20arena.%20Give%20the%20Titan%203%2C000%20HP%20as%20a%20first%20test%20and%20record%20how%20long%20the%20encounter%20lasts%20at%20normal%20player%20stats.%20Award%20loot%20once%2C%20return%20us%20to%20the%20lobby%20and%20let%20us%20equip%20a%20drop%20or%20upgrade%20at%20the%20blacksmith.%20Confirm%20inventory%2C%20XP%20and%20coins%20survive%20rejoining.%20Leave%20publishing%20to%20me.&model=claude-fable-5-2>

## 8. Make the important moments easy to hear and see

Claude came back with 32 sounds on the list. Start with the ones that tell you something happened. Can you tell when a hit lands, when the gate opens and when you’ve picked up something rare?

~~~text
Read the game plan and make a table of sound cues, their triggers and any existing audio IDs. Group them into player, golem, Titan, UI, loot and music. Start with a hit, a gate opening and a rare drop. Quote the available Higgsfield audio options and wait for approval. Let me audition those cues before making the rest. Keep the calm lobby music and boss music on separate volume controls.
~~~

<https://claude.ai/new?q=Read%20the%20game%20plan%20and%20make%20a%20table%20of%20sound%20cues%2C%20their%20triggers%20and%20any%20existing%20audio%20IDs.%20Group%20them%20into%20player%2C%20golem%2C%20Titan%2C%20UI%2C%20loot%20and%20music.%20Start%20with%20a%20hit%2C%20a%20gate%20opening%20and%20a%20rare%20drop.%20Quote%20the%20available%20Higgsfield%20audio%20options%20and%20wait%20for%20approval.%20Let%20me%20audition%20those%20cues%20before%20making%20the%20rest.%20Keep%20the%20calm%20lobby%20music%20and%20boss%20music%20on%20separate%20volume%20controls.&model=claude-fable-5-2>

~~~text
In Studio, add a brief flash, sparks and a floating damage number on a hit. Add a short trail to the spin and dash. For the Titan, show a warning circle before the slam, then trigger the shockwave on impact. Test the timing with the sound muted. I should be able to see where to move before the effect lands. Keep the boss bar readable.
~~~

<https://claude.ai/new?q=In%20Studio%2C%20add%20a%20brief%20flash%2C%20sparks%20and%20a%20floating%20damage%20number%20on%20a%20hit.%20Add%20a%20short%20trail%20to%20the%20spin%20and%20dash.%20For%20the%20Titan%2C%20show%20a%20warning%20circle%20before%20the%20slam%2C%20then%20trigger%20the%20shockwave%20on%20impact.%20Test%20the%20timing%20with%20the%20sound%20muted.%20I%20should%20be%20able%20to%20see%20where%20to%20move%20before%20the%20effect%20lands.%20Keep%20the%20boss%20bar%20readable.&model=claude-fable-5-2>

## 9. Make the game page and play a real run

For the Roblox listing, I used the same artwork I’d already picked for the game. If you make a thumbnail that promises a massive lava boss, players should actually get to see that boss.

~~~text
Use our approved Titan, gear, lobby and gameplay screenshots as references. Give me a cost estimate and wait for approval. Use Higgsfield to make one square Roblox experience icon and three 16:9 game thumbnails. Show the party facing the Titan, the blacksmith and glowing portal, and a simple loot reveal. Keep each image readable at small size, with one main action and no text. Show the four options together. Don’t upload or publish them.
~~~

<https://claude.ai/new?q=Use%20our%20approved%20Titan%2C%20gear%2C%20lobby%20and%20gameplay%20screenshots%20as%20references.%20Give%20me%20a%20cost%20estimate%20and%20wait%20for%20approval.%20Use%20Higgsfield%20to%20make%20one%20square%20Roblox%20experience%20icon%20and%20three%2016%3A9%20game%20thumbnails.%20Show%20the%20party%20facing%20the%20Titan%2C%20the%20blacksmith%20and%20glowing%20portal%2C%20and%20a%20simple%20loot%20reveal.%20Keep%20each%20image%20readable%20at%20small%20size%2C%20with%20one%20main%20action%20and%20no%20text.%20Show%20the%20four%20options%20together.%20Don%E2%80%99t%20upload%20or%20publish%20them.&model=claude-fable-5-2>

I published the game as My First Game and joined it from Roblox. Getting to the Titan and beating him were two very different problems. I ended up giving myself 10,000 HP and 20× damage just to see the ending.

The Titan fell back into the lava, I picked up Sapphire Leggings and I headed back to the blacksmith. It didn’t tell me whether a level-three player could win. For your own game, keep those boosts in a private test and do another run with normal stats.

~~~text
Walk me through a final playtest on a private copy. Check a fresh spawn, the portal, all three room gates, the Titan intro, loot, return to the lobby, a blacksmith upgrade and a second run. Check that no temporary health, damage or movement boosts remain. Separate what you verified from what I need to test myself. Don’t publish or change audience settings.
~~~

<https://claude.ai/new?q=Walk%20me%20through%20a%20final%20playtest%20on%20a%20private%20copy.%20Check%20a%20fresh%20spawn%2C%20the%20portal%2C%20all%20three%20room%20gates%2C%20the%20Titan%20intro%2C%20loot%2C%20return%20to%20the%20lobby%2C%20a%20blacksmith%20upgrade%20and%20a%20second%20run.%20Check%20that%20no%20temporary%20health%2C%20damage%20or%20movement%20boosts%20remain.%20Separate%20what%20you%20verified%20from%20what%20I%20need%20to%20test%20myself.%20Don%E2%80%99t%20publish%20or%20change%20audience%20settings.&model=claude-fable-5-2>

When you’re happy with the normal run, review the audience settings, icon, thumbnails and description in Roblox yourself.

## Start with one door

If you’re following along tonight, try the gray room first. Get your character through the door. Then make the lava gate, drop it into the same opening and try again. That’s the point where a picture of a dungeon starts feeling like your game.

Set up Higgsfield in Claude Code and paste the first prompt into your project.

<https://higgsfield.ai/mcp>

SAVE UP TO 75% ON AN ELIGIBLE HIGGSFIELD PLAN
Apply HIGGSGIFT_75

<https://higgsfield.ai/me/settings/promo?code=HIGGSGIFT_75&rpOnClaim=%2Fpricing%3Ftype%3Dprivate%26period%3Dannual%26scrollTo%3Dplans%26plan%3Dultra%26credits%3D9000>