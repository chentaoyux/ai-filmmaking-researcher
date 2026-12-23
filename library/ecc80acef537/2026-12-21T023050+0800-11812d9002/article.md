# Build a Roblox Game in 2 Hours With Claude: Every Prompt + Both Skills

https://higgsfield.ai/@sanjii/blogs/build-a-roblox-game-in-2-hours-with-claude-every-prompt-both-skills

## Recreate Everything

What it does: One prompt that runs this whole guide in Claude: the mascot, the game in three passes, the visuals, the shop and the first TikTok. Connect Higgsfield and Roblox Studio first (Step 1).

~~~text
Use the roblox-game-builder and roblox-tiktok skills. You are connected to Roblox Studio through its MCP and to Higgsfield. Build a collector simulator called "Capy Crew" starring Capy, a chubby capybara with a tiny orange on his head. Work in this order and stop after every step so I can hit Play or approve:
1. Mascot. Use Higgsfield to generate 4 concept variations of Capy: chunky stylized 3D proportions, clean studio background, front three-quarter view, 1:1. Wait for my pick and use it as the reference for everything after.
2. Game, in three passes. First the world only: a bright low-poly island, a spawn, 6 player plots, an egg pedestal and a sell ring, every part named and grouped in folders. Then the core loop: units drop collectibles, the sell ring turns them into Coins, Coins buy eggs, eggs hatch units, a simple UI, saved data. Then progression: six rarities from Common to Secret, three identical units merge, Rebirth for a permanent multiplier.
3. Visuals. Turn the Capy reference into a game-ready GLB with baked texture colors, import it without recoloring, and build the 6 rarity tiers from that one mesh with materials, accessories and ParticleEmitters.
4. Art and sound. Generate the game icon (1:1), the thumbnail (16:9), 5 Daily Shop skin cards (Cyber, Galaxy, Lava, Diamond, Shadow) and a custom sound set.
5. Monetization. Make a Robux price table for game passes (2x Cash, Auto-Collect) and developer products (Coin Packs, Luck Boost, Skip Rebirth), write the MarketplaceService script for my Creator Hub IDs, and make the first 5 minutes generous.
6. TikTok. Write a 9:16 video of 25-30 seconds on five beats (hook, rising action, conflict, comeback, payoff) that uses the real game loop. Show me the script first, then generate and animate every shot with Capy on-model and end on the card "Search Capy Crew on Roblox".
~~~

<https://claude.ai/new?q=Use%20the%20roblox-game-builder%20and%20roblox-tiktok%20skills.%20You%20are%20connected%20to%20Roblox%20Studio%20through%20its%20MCP%20and%20to%20Higgsfield.%20Build%20a%20collector%20simulator%20called%20%22Capy%20Crew%22%20starring%20Capy%2C%20a%20chubby%20capybara%20with%20a%20tiny%20orange%20on%20his%20head.%20Work%20in%20this%20order%20and%20stop%20after%20every%20step%20so%20I%20can%20hit%20Play%20or%20approve%3A%0A1.%20Mascot.%20Use%20Higgsfield%20to%20generate%204%20concept%20variations%20of%20Capy%3A%20chunky%20stylized%203D%20proportions%2C%20clean%20studio%20background%2C%20front%20three-quarter%20view%2C%201%3A1.%20Wait%20for%20my%20pick%20and%20use%20it%20as%20the%20reference%20for%20everything%20after.%0A2.%20Game%2C%20in%20three%20passes.%20First%20the%20world%20only%3A%20a%20bright%20low-poly%20island%2C%20a%20spawn%2C%206%20player%20plots%2C%20an%20egg%20pedestal%20and%20a%20sell%20ring%2C%20every%20part%20named%20and%20grouped%20in%20folders.%20Then%20the%20core%20loop%3A%20units%20drop%20collectibles%2C%20the%20sell%20ring%20turns%20them%20into%20Coins%2C%20Coins%20buy%20eggs%2C%20eggs%20hatch%20units%2C%20a%20simple%20UI%2C%20saved%20data.%20Then%20progression%3A%20six%20rarities%20from%20Common%20to%20Secret%2C%20three%20identical%20units%20merge%2C%20Rebirth%20for%20a%20permanent%20multiplier.%0A3.%20Visuals.%20Turn%20the%20Capy%20reference%20into%20a%20game-ready%20GLB%20with%20baked%20texture%20colors%2C%20import%20it%20without%20recoloring%2C%20and%20build%20the%206%20rarity%20tiers%20from%20that%20one%20mesh%20with%20materials%2C%20accessories%20and%20ParticleEmitters.%0A4.%20Art%20and%20sound.%20Generate%20the%20game%20icon%20(1%3A1)%2C%20the%20thumbnail%20(16%3A9)%2C%205%20Daily%20Shop%20skin%20cards%20(Cyber%2C%20Galaxy%2C%20Lava%2C%20Diamond%2C%20Shadow)%20and%20a%20custom%20sound%20set.%0A5.%20Monetization.%20Make%20a%20Robux%20price%20table%20for%20game%20passes%20(2x%20Cash%2C%20Auto-Collect)%20and%20developer%20products%20(Coin%20Packs%2C%20Luck%20Boost%2C%20Skip%20Rebirth)%2C%20write%20the%20MarketplaceService%20script%20for%20my%20Creator%20Hub%20IDs%2C%20and%20make%20the%20first%205%20minutes%20generous.%0A6.%20TikTok.%20Write%20a%209%3A16%20video%20of%2025-30%20seconds%20on%20five%20beats%20(hook%2C%20rising%20action%2C%20conflict%2C%20comeback%2C%20payoff)%20that%20uses%20the%20real%20game%20loop.%20Show%20me%20the%20script%20first%2C%20then%20generate%20and%20animate%20every%20shot%20with%20Capy%20on-model%20and%20end%20on%20the%20card%20%22Search%20Capy%20Crew%20on%20Roblox%22.&model=claude-fable-5-2>

## Why Roblox, and why now

Roblox is YouTube for games. Anyone can publish one for free, and once players stick around, the platform starts recommending it. In Starter Story's "I Spent 24 Hours With Roblox Millionaires", one developer's game makes about $45K a month and another's about $25K. Both had programmers and small teams behind them.

This is a different test: one person, no code, no 3D modeling, two hours from an empty Roblox Studio to a published game, then seven days to see what it earns. The game is Capy Crew, a collector simulator about a capybara with a tiny orange on his head.

## The money math

Players pay in Robux. Roblox keeps 30%, and what's left converts to dollars through Developer Exchange at $3,800 per 1,000,000 Robux.

Robux spent × 0.7 × $0.0038 = your payout

Robux spent in your game

	

Your payout




100,000

	

$266




401,300 (Capy Crew, first 7 days)

	

$1,067




1,000,000

	

$2,660

Capy Crew took 401,300 Robux in its first seven days: $1,067.46 after Roblox's cut, and $1,008.46 after $39 for Higgsfield and $20 for Claude Pro. One thing these videos usually leave out: you can't cash out until you've earned 30,000 Robux.

- Claude builds the game: it writes every script and drives Roblox Studio for you.
- Higgsfield makes everything players see: the mascot, the 3D model, the icon, the shop skins and the TikToks.

## Step 1: Set it up once

Three connections, about five minutes. Higgsfield has a Free plan, so you can try the connector before you pay for anything. I built this game on Plus.

- In Claude, open Customize → Connectors, click Add custom connector, name it Higgsfield, paste mcp.higgsfield.ai/mcp and log into your Higgsfield account.
- In Roblox Studio, open a new Baseplate, then go to Assistant → Assistant Settings → MCP Servers and switch on Enable Studio as MCP server.
- Under Quick connect, turn on Claude Desktop and restart the Claude app. Studio shows "MCP Ready" in the corner when the link is up.
- Download both skills below and upload them in Claude under Customize → Skills: roblox-game-builder.skill and roblox-tiktok.skill.

roblox-game-builder.skill
SKIL

roblox-tiktok.skill
SKIL

What it does: Confirms that Claude can change things inside Studio before you ask it for a whole world. If a red cube shows up, you're connected.

~~~text
Create one red cube in the middle of the baseplate.
~~~

<https://claude.ai/new?q=Create%20one%20red%20cube%20in%20the%20middle%20of%20the%20baseplate.&model=claude-fable-5-2>

## Step 2: Pick a game that already works

The biggest mistake is inventing a brand-new game. The developer behind that $45K game spent three years and about $300,000 on his dream game, and it flopped. Then he gave himself two weeks to build something simple, and that one became the hit.

So take a format kids already know how to play: a collector simulator. The whole genre is four moves:

- Your units make a resource.
- You sell it for coins.
- Coins buy eggs.
- Eggs hatch rarer units.

All the game needs on top is a character that stops a thumb mid-scroll.

## Step 3: Generate the mascot



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/ef02dc69-cdde-4263-9fa3-d9dc3153ee1d.jpg>)

What it does: Generates four mascot options in one go. The clean studio background matters: it's what lets you turn the winner into a 3D model a few minutes later.

~~~text
Use Higgsfield to generate 4 concept variations of a quirky, cute, expressive Roblox simulator mascot character: a chubby capybara with a tiny orange balanced on his head, chunky stylized 3D proportions, vibrant colors, clean studio background, front three-quarter view --ar 1:1
~~~

<https://claude.ai/new?q=Use%20Higgsfield%20to%20generate%204%20concept%20variations%20of%20a%20quirky%2C%20cute%2C%20expressive%20Roblox%20simulator%20mascot%20character%3A%20a%20chubby%20capybara%20with%20a%20tiny%20orange%20balanced%20on%20his%20head%2C%20chunky%20stylized%203D%20proportions%2C%20vibrant%20colors%2C%20clean%20studio%20background%2C%20front%20three-quarter%20view%20--ar%201%3A1&model=claude-fable-5-2>

Pick fast. Mine is the capybara in the red bandana. His name is Capy, and the game is Capy Crew.

Tip:
 Clean up the pick before you send it to 3D. Ask Higgsfield to remove anything floating next to the character, like sparkles or emphasis strokes, or it turns into stray geometry. Then attach the final Capy image as the reference to every generation from here on.

## Step 4: Build the game in three passes

Everything runs in one Claude chat, in this order. Hit Play after each pass. One giant prompt is where the AI breaks things.

### Pass 1: The world



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/e16b1176-4cda-4df4-a146-859f727c3d4b.jpg>)

What it does: Builds the island, six player plots, the spawn, the egg pedestal and the sell ring through the Studio connection, and groups everything into folders. No gameplay yet.

~~~text
You are connected to Roblox Studio through its MCP. We are building a simulator called "Capy Crew" starring Capy, a chubby capybara with an orange on his head. Pass 1 of 3: the world only, no gameplay scripts yet. Build a bright low-poly island: a central spawn, one plot per player (up to 6), an egg pedestal next to spawn, and a glowing sell ring. Add lighting, a skybox and simple terrain. Keep every part named and grouped in folders so later passes can find them. When you finish, list what you built and stop.
~~~

<https://claude.ai/new?q=You%20are%20connected%20to%20Roblox%20Studio%20through%20its%20MCP.%20We%20are%20building%20a%20simulator%20called%20%22Capy%20Crew%22%20starring%20Capy%2C%20a%20chubby%20capybara%20with%20an%20orange%20on%20his%20head.%20Pass%201%20of%203%3A%20the%20world%20only%2C%20no%20gameplay%20scripts%20yet.%20Build%20a%20bright%20low-poly%20island%3A%20a%20central%20spawn%2C%20one%20plot%20per%20player%20(up%20to%206)%2C%20an%20egg%20pedestal%20next%20to%20spawn%2C%20and%20a%20glowing%20sell%20ring.%20Add%20lighting%2C%20a%20skybox%20and%20simple%20terrain.%20Keep%20every%20part%20named%20and%20grouped%20in%20folders%20so%20later%20passes%20can%20find%20them.%20When%20you%20finish%2C%20list%20what%20you%20built%20and%20stop.&model=claude-fable-5-2>

### Pass 2: The core loop

What it does: Writes the gameplay scripts: one starter unit per plot, collectibles every few seconds, selling in the ring, buying eggs, a simple UI and saved progress.

~~~text
Pass 2 of 3: the core loop. Each player starts with one Capy unit on their plot (max 6 active units per plot). Units drop a collectible every few seconds. Walking into the sell ring converts everything the player carries into Coins. Coins buy an egg at the pedestal; an egg hatches one new unit onto the plot. Add a simple UI: coin counter, carry counter, egg price. Save player data between sessions. Do not add rarities, merging or rebirth yet.
~~~

<https://claude.ai/new?q=Pass%202%20of%203%3A%20the%20core%20loop.%20Each%20player%20starts%20with%20one%20Capy%20unit%20on%20their%20plot%20(max%206%20active%20units%20per%20plot).%20Units%20drop%20a%20collectible%20every%20few%20seconds.%20Walking%20into%20the%20sell%20ring%20converts%20everything%20the%20player%20carries%20into%20Coins.%20Coins%20buy%20an%20egg%20at%20the%20pedestal%3B%20an%20egg%20hatches%20one%20new%20unit%20onto%20the%20plot.%20Add%20a%20simple%20UI%3A%20coin%20counter%2C%20carry%20counter%2C%20egg%20price.%20Save%20player%20data%20between%20sessions.%20Do%20not%20add%20rarities%2C%20merging%20or%20rebirth%20yet.&model=claude-fable-5-2>

### Pass 3: Progression

What it does: Adds the part that keeps players longer than a minute: six rarities with hatch odds, merging and Rebirth.

~~~text
Pass 3 of 3: progression. Add six rarities from Common to Secret with hatch chances shown on the egg. Rarer units earn more. Three identical units merge into one stronger unit. Add Rebirth: reset coins and units for a permanent earnings multiplier, with a button that shows the price. Rebalance prices so a new player reaches a first rebirth in about 10 minutes.
~~~

<https://claude.ai/new?q=Pass%203%20of%203%3A%20progression.%20Add%20six%20rarities%20from%20Common%20to%20Secret%20with%20hatch%20chances%20shown%20on%20the%20egg.%20Rarer%20units%20earn%20more.%20Three%20identical%20units%20merge%20into%20one%20stronger%20unit.%20Add%20Rebirth%3A%20reset%20coins%20and%20units%20for%20a%20permanent%20earnings%20multiplier%2C%20with%20a%20button%20that%20shows%20the%20price.%20Rebalance%20prices%20so%20a%20new%20player%20reaches%20a%20first%20rebirth%20in%20about%2010%20minutes.&model=claude-fable-5-2>

## Step 5: What broke and how I fixed it

After pass three, half my game was broken. I can't read the code, so I didn't try. Hit Play, screenshot what's wrong, circle it, and tell Claude in one sentence what was supposed to happen.

- Units fell through the floor. "Hatched units should stand on my plot, not fall through it."
- Rebirth wiped everything. "After a rebirth, I should still have one starter unit."
- Every merge fired twice. My plot said 7 units out of 6. It wasn't the merge logic: Claude had created two copies of the same script. If you see doubled results anywhere, ask it to check for duplicate scripts first.

Tip:
 All three fixes are already inside the game skill, so with the skill loaded you shouldn't have to debug them from scratch.

## Step 6: Make it look like a real game

The loop works, and it looks like it was made in 2009. Time to replace the gray blocks.

### The 3D mascot

What it does: Turns the 2D Capy into a game-ready GLB with the colors baked into the texture. The last sentence matters: without it, Claude tends to "fix" an imported mesh by painting over it, and you get a gray blob.

~~~text
Take our selected Capy reference image and generate a game-ready stylized 3D model in GLB format with baked texture colors ready for Roblox Studio import. Do not overwrite or recolor the imported mesh textures.
~~~

<https://claude.ai/new?q=Take%20our%20selected%20Capy%20reference%20image%20and%20generate%20a%20game-ready%20stylized%203D%20model%20in%20GLB%20format%20with%20baked%20texture%20colors%20ready%20for%20Roblox%20Studio%20import.%20Do%20not%20overwrite%20or%20recolor%20the%20imported%20mesh%20textures.&model=claude-fable-5-2>

### The rarity army



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/8f30f87f-44aa-4842-afa4-06297c2b26fc.jpg>)

What it does: Builds all six rarity tiers from that one mesh inside Studio, by changing materials, colors, small accessories and particle effects. You don't model anything.

~~~text
Take our imported Capy 3D mesh and procedurally generate 6 rarity tiers (Common, Uncommon, Rare, Epic, Mythic, Secret) inside Studio by varying materials, colors, small accessories, and ParticleEmitters.
~~~

<https://claude.ai/new?q=Take%20our%20imported%20Capy%203D%20mesh%20and%20procedurally%20generate%206%20rarity%20tiers%20(Common%2C%20Uncommon%2C%20Rare%2C%20Epic%2C%20Mythic%2C%20Secret)%20inside%20Studio%20by%20varying%20materials%2C%20colors%2C%20small%20accessories%2C%20and%20ParticleEmitters.&model=claude-fable-5-2>

### Icon and thumbnail

What it does: Generates the square icon and the 16:9 thumbnail. Run it while Claude is still wiring the 3D units into the game: one chat builds, the other generates.

~~~text
Use Higgsfield to generate a bright, high-contrast Roblox simulator game icon (1:1) and thumbnail (16:9) featuring Capy, glowing coins, rare pets, and bold 3D title "Capy Crew"
~~~

<https://claude.ai/new?q=Use%20Higgsfield%20to%20generate%20a%20bright%2C%20high-contrast%20Roblox%20simulator%20game%20icon%20(1%3A1)%20and%20thumbnail%20(16%3A9)%20featuring%20Capy%2C%20glowing%20coins%2C%20rare%20pets%2C%20and%20bold%203D%20title%20%22Capy%20Crew%22&model=claude-fable-5-2>

### Sound

What it does: Replaces the rough default Roblox sound effects with a custom set, generated in the same chat.

~~~text
Use Higgsfield to generate a custom sound set for Capy Crew and wire each sound to its event in Studio: a short cute pop for pickup, a bright coin cha-ching for sell, an egg crack with a sparkle chime for hatch, a whoosh that lands in a magical ding for merge, a short triumphant fanfare for rebirth, a soft click for buttons, and cheerful bouncy background music as a seamless loop (marimba, ukulele, 110 bpm, instrumental, no vocals).
~~~

<https://claude.ai/new?q=Use%20Higgsfield%20to%20generate%20a%20custom%20sound%20set%20for%20Capy%20Crew%20and%20wire%20each%20sound%20to%20its%20event%20in%20Studio%3A%20a%20short%20cute%20pop%20for%20pickup%2C%20a%20bright%20coin%20cha-ching%20for%20sell%2C%20an%20egg%20crack%20with%20a%20sparkle%20chime%20for%20hatch%2C%20a%20whoosh%20that%20lands%20in%20a%20magical%20ding%20for%20merge%2C%20a%20short%20triumphant%20fanfare%20for%20rebirth%2C%20a%20soft%20click%20for%20buttons%2C%20and%20cheerful%20bouncy%20background%20music%20as%20a%20seamless%20loop%20(marimba%2C%20ukulele%2C%20110%20bpm%2C%20instrumental%2C%20no%20vocals).&model=claude-fable-5-2>

## Step 7: Add the shop

The developer with the $25K game runs his whole model on a daily shop: skins and coins. With Higgsfield inside the chat, every image you generate is something you can put in that shop.

### Daily shop skins



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/0963c750-f177-4f8c-aee9-ca97249fb71f.jpg>)

What it does: Generates five themed skin cards. Each one costs a few cents to make and goes into the shop at 49 Robux.

~~~text
Generate 5 themed skin variants of Capy for our in-game Daily Shop: Cyber, Galaxy, Lava, Diamond, and Shadow, formatted as clean shop item cards --ar 1:1
~~~

<https://claude.ai/new?q=Generate%205%20themed%20skin%20variants%20of%20Capy%20for%20our%20in-game%20Daily%20Shop%3A%20Cyber%2C%20Galaxy%2C%20Lava%2C%20Diamond%2C%20and%20Shadow%2C%20formatted%20as%20clean%20shop%20item%20cards%20--ar%201%3A1&model=claude-fable-5-2>

### Prices and products

What it does: Maps out the Robux prices and writes the MarketplaceService script. You create the passes and products in Creator Hub, paste the IDs back into the chat, and Claude wires them in.

~~~text
Create a monetization table for Capy Crew with Robux prices for Gamepasses (2x Cash, Auto-Collect) and Developer Products (Coin Packs, Luck Boost, Skip Rebirth), and write the MarketplaceService script to connect our Creator Hub Asset IDs.
~~~

<https://claude.ai/new?q=Create%20a%20monetization%20table%20for%20Capy%20Crew%20with%20Robux%20prices%20for%20Gamepasses%20(2x%20Cash%2C%20Auto-Collect)%20and%20Developer%20Products%20(Coin%20Packs%2C%20Luck%20Boost%2C%20Skip%20Rebirth)%2C%20and%20write%20the%20MarketplaceService%20script%20to%20connect%20our%20Creator%20Hub%20Asset%20IDs.&model=claude-fable-5-2>

The table Capy Crew shipped with:

Item

	

Type

	

Price, Robux

	

What it gives




2x Cash

	

Game pass

	

199

	

everything you sell is worth double, forever




Auto-Collect

	

Game pass

	

149

	

oranges fly to the player on their own




Handful of Coins

	

Developer product

	

25

	

500 coins




Bag of Coins

	

Developer product

	

79

	

2,500 coins




Vault of Coins

	

Developer product

	

199

	

10,000 coins




Luck Boost

	

Developer product

	

49

	

15 minutes: every egg rolls its rarity twice




Skip Rebirth

	

Developer product

	

99

	

an instant rebirth, no coins needed




Skins: Cyber, Galaxy, Lava, Diamond, Shadow

	

Developer product

	

49 each

	

a new look for all your Capys; three of the five are in the shop each day

### The first five minutes

What it does: Makes the start generous on purpose. In another creator's AI Roblox test, the very first player quit right after the tutorial because they couldn't afford a second egg.

~~~text
Balance the first 5 minutes of gameplay to be generous: give new players enough starting coins for an immediate second purchase right after the tutorial.
~~~

<https://claude.ai/new?q=Balance%20the%20first%205%20minutes%20of%20gameplay%20to%20be%20generous%3A%20give%20new%20players%20enough%20starting%20coins%20for%20an%20immediate%20second%20purchase%20right%20after%20the%20tutorial.&model=claude-fable-5-2>

In Capy Crew a new player starts with 25 coins. The first egg costs 10 and the second 15, so the second purchase happens right away.

## Step 8: Publish, and skip the ads

Hit Publish inside Studio and switch the game to public. It's live, with zero players and zero Robux. This is where most people stop.

Don't buy ads on a cold game. In "I Tried Making a Viral Roblox Game With AI", the creator spent $6.24 on Roblox ads for 83,000 impressions and had zero active players the next day. Kids find new games through short videos, and you already have the character.

## Step 9: Build the TikTok machine

Use an older TikTok account instead of a fresh one: brand-new accounts can sit at zero views for their first uploads. The name, the avatar and the bio come from the same chat, with Capy as the reference.

### Break down what already works

What it does: Breaks three viral Roblox story TikToks down shot by shot and gives you the pattern they share as a checklist. Paste the three links into the same message.

~~~text
Analyze these three viral Roblox story TikToks from the last 30 days on small accounts. Break each one down shot by shot: what is on screen in the first second, how long each shot lasts, where the conflict starts, how it ends. Then give me the pattern they share as a checklist I can reuse.
~~~

<https://claude.ai/new?q=Analyze%20these%20three%20viral%20Roblox%20story%20TikToks%20from%20the%20last%2030%20days%20on%20small%20accounts.%20Break%20each%20one%20down%20shot%20by%20shot%3A%20what%20is%20on%20screen%20in%20the%20first%20second%2C%20how%20long%20each%20shot%20lasts%2C%20where%20the%20conflict%20starts%2C%20how%20it%20ends.%20Then%20give%20me%20the%20pattern%20they%20share%20as%20a%20checklist%20I%20can%20reuse.&model=claude-fable-5-2>

- First frame. Something is moving straight at the camera.
- Pace. No shot is longer than three seconds.
- Story. Five beats: hook, rising action, conflict, comeback, payoff.

The trick that sells the game: the story of the TikTok is the loop of the game. This is the first Capy Crew video, 13 shots in 28 seconds:

Beat

	

What happens

	

The game mechanic




Hook

	

Capy sprints at the camera with a giant villain behind him

	

the server, other players




Rising

	

He's the weakest player: one capybara, one orange, one coin

	

units, selling




Conflict

	

The villain takes everything. Coins: 0

	

losing it all




Comeback

	

One last coin, one last egg, and a Secret hatches at 0.1%

	

eggs, rarities




Payoff

	

He hits Rebirth and ends up first on the server

	

rebirth

### One chat, one TikTok



[IMG](<https://d2ol7oe51mr4n9.cloudfront.net/user_3CP7fXM9245iqnzzAR3d5ZvCWkE/cbd5fae0-aee2-49b6-913e-b52d198132eb.jpg>)

What it does: Writes a 25-to-30-second vertical script on the five beats, generates a keyframe for every shot with Capy as the reference, animates each one, adds sound effects and ends on the search card. It stops once, after the script, so you can read it before any credits are spent.

~~~text
Use the Roblox TikTok skill and the Capy reference image. Write a 9:16 TikTok of 25–30 seconds on the five-beat pattern above. The story must use what the player actually does in Capy Crew: hatching eggs, rare units, rebirth. For each shot: generate a keyframe in Higgsfield with Capy on-model, animate it into a 1–3 second clip, add sound effects. Assemble the final video and end on a card: "Search Capy Crew on Roblox". Show me the script first and wait for my OK.
~~~

<https://claude.ai/new?q=Use%20the%20Roblox%20TikTok%20skill%20and%20the%20Capy%20reference%20image.%20Write%20a%209%3A16%20TikTok%20of%2025%E2%80%9330%20seconds%20on%20the%20five-beat%20pattern%20above.%20The%20story%20must%20use%20what%20the%20player%20actually%20does%20in%20Capy%20Crew%3A%20hatching%20eggs%2C%20rare%20units%2C%20rebirth.%20For%20each%20shot%3A%20generate%20a%20keyframe%20in%20Higgsfield%20with%20Capy%20on-model%2C%20animate%20it%20into%20a%201%E2%80%933%20second%20clip%2C%20add%20sound%20effects.%20Assemble%20the%20final%20video%20and%20end%20on%20a%20card%3A%20%22Search%20Capy%20Crew%20on%20Roblox%22.%20Show%20me%20the%20script%20first%20and%20wait%20for%20my%20OK.&model=claude-fable-5-2>

What it does: Makes three more videos with different stories, in the same style, from the same character.

~~~text
Make three more, different stories.
~~~

<https://claude.ai/new?q=Make%20three%20more%2C%20different%20stories.&model=claude-fable-5-2>

On credits: each video is 13 keyframes and 13 clips. That's about 190 credits at 480p and about 870 at 1080p, which is what I used.

Tip:
 If Higgsfield rejects an animation, send it again before you change anything. Three of my four rejections went through unchanged on the second try.

### The bridge into the game

The game's name goes in three places: the caption, the on-screen text and the pinned comment. Every TikTok also gets its own code (CAPY, ORANGE, SECRET), so you can see which video brought the players in. All three unlock the same reward: 500 coins and a free Rare.

- Spacing. Leave 48 hours between your first uploads.
- One number. Watch the two-second hold rate. If people don't swipe away in the first frame, the algorithm keeps pushing the video.
- Patience. Don't judge the format by the first upload. On a quiet account it's mostly a coin flip.

## The whole formula on one screen

Screenshot this table; it is the entire playbook.

Part

	

What to do




Tools

	

Claude, the Higgsfield connector and the Roblox Studio MCP server, with both skills uploaded




Idea

	

A collector simulator: units make a resource, you sell it, coins buy eggs, eggs hatch rarer units




Mascot

	

Four options, pick one, clean it up, reuse it as the reference everywhere




Game

	

Three passes: world, core loop, progression. Hit Play after each one




Fixes

	

Screenshot, circle, one sentence. Check for duplicate scripts first




Visuals

	

A GLB mascot, six rarities from one mesh, icon, thumbnail, custom sound




Shop

	

Five skins at 49 Robux, two game passes, coin packs and a generous first five minutes




Players

	

No ads. Five-beat TikToks that end on "Search Capy Crew on Roblox", each with its own code




Money

	

Robux spent × 0.7 × $0.0038. You can cash out from 30,000 Robux

It's not a magic button. You still have to watch the numbers and fix what's leaking. But the game is one asset and the TikTok page is a second one, and each feeds the other: the videos fill the game, and the game gives the videos their story.

READY TO BUILD YOUR OWN?
GO!

<https://higgsfield.ai/ab/solybe>